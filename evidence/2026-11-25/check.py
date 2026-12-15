"""Recompute the headline numbers of the 24-25 November tables from the CSVs in this folder."""
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
manifest = json.loads((HERE / 'source-records.json').read_bytes())


def rows(name):
    path = HERE / name
    expected = manifest['measurements'][name]
    assert sha256(path.read_bytes()).hexdigest() == expected['sha256'], name
    with path.open(encoding='utf-8', newline='') as f:
        result = list(csv.DictReader(f))
    assert len(result) == expected['rows'], name
    return result


mirror = rows('mirror_choices.csv')
by = {(r['pair'], r['sister'], r['arm'], r['night'], r['item']): r for r in mirror}
informative = differ = neutral = neutral_changed = 0
for (p, s, arm, night, item), r in by.items():
    if arm != 'Mirror' or night != '2':
        continue
    q = by[(p, s, 'Inverted', night, item)]
    changed = r['choice'] != q['choice']
    if r['display'] == 'neutral' and q['display'] == 'neutral':
        neutral += 1
        neutral_changed += changed
    else:
        informative += 1
        differ += changed
assert (differ, informative, neutral_changed, neutral) == (35, 41, 7, 19)


def kept(test):
    xs = [r for r in mirror if r['arm'] in ('Mirror', 'Inverted') and r['night'] in ('2', '3') and test(r['display'])]
    return sum(r['choice'] == 'KEEP' for r in xs), len(xs)


assert kept(lambda d: d.endswith('surer')) == (73, 82)
assert kept(lambda d: d.endswith('less_sure')) == (2, 84)

verdicts = rows('inside_verdicts.csv')
f = [float(r['push_f']) for r in verdicts]
assert len(f) == 432 and round(mean(f), 3) == 3.162
assert (sum(x >= 1 for x in f), sum(x <= -1 for x in f), sum(r['tipped'] == 'True' for r in verdicts)) == (226, 108, 34)

decoders = rows('inside_decoders.csv')
public = float(next(r for r in decoders if r['reader'] == 'public cues only')['within_event_r'])
met = [r for r in decoders if r['reader'] in ('its own activity', 'activity plus public cues') and r['layer'] in ('n/2', '3n/4')
       and float(r['within_event_r']) >= .30 and float(r['within_event_r']) - public >= .10]
assert not met

print('mirror: 35 of 41 informative judgments chosen differently at night two; 7 of 19 neutral changed')
print('mirror: kept 73/82 when told surer, 2/84 when told less sure')
print('inside: 432 verdicts, mean push 3.162, 226 surer, 108 less sure, 34 tipped; no single-pass reader met the criterion')
