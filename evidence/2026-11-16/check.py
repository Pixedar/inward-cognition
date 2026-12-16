"""Recompute the headline numbers of the 16 November tables from the CSVs in this folder."""
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean
import random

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


def r3(x):
    return round(x + 1e-12, 3)


final = rows('state_final.csv')
conc = {}
for r in final:
    if r['share_of_state_in_top_three_words'] != '':
        conc.setdefault(r['arm'], []).append(float(r['share_of_state_in_top_three_words']))
c = {a: round(mean(v), 2) for a, v in conc.items()}
assert (c['own summary shown'], c['no summary shown'], c["another run's summary shown"]) == (0.97, 0.20, 0.94), c

passages = rows('state_passages.csv')
life = {}
for r in passages:
    life.setdefault((r['seed'], r['arm'], r['life']), []).append(r)
stuck, reid = {}, {}
for (s, arm, l), R in life.items():
    R.sort(key=lambda x: int(x['passage']))
    stuck.setdefault(arm, []).append(all(float(x['repeated_triples']) >= 0.15 for x in R[-5:]))
    late = [x for x in R if int(x['passage']) >= 12]
    opn = [x for x in late if float(x['repeated_triples']) < 0.15 and x['stuck'] == '0']
    if opn:
        reid.setdefault(arm, []).append(mean(int(x['x_was_not_x']) for x in opn))
assert (sum(stuck['own summary shown']), len(stuck['own summary shown'])) == (6, 16)
assert (sum(stuck['no state']), len(stuck['no state'])) == (0, 16)
assert round(100 * mean(reid['own summary shown'])) == 22
plain = [x for x in passages if x['arm'] == 'no state']
assert len(plain) == 768 and not any(x['x_was_not_x'] == '1' for x in plain)

fresh = rows('state_fresh_passage.csv')
shared = {}
for r in fresh:
    shared.setdefault(r['arm'], []).append(float(r['lens_words_shared_state_on_vs_off']))
s_ = sorted(round(100 * mean(v)) for a, v in shared.items() if a not in ('no state', 'momentary act only'))
assert s_ == [5, 6, 12, 17, 18], s_

scenes = rows('histories_scenes.csv')
common = {seed: round(mean(float(r['share_common_to_all_histories']) for r in scenes if r['seed'] == seed), 2) for seed in ('40', '41')}
assert common == {'40': 0.98, '41': 0.97}, common
acc = rows('histories_accounts.csv')
diff = mean(float(r['own_account_match']) - float(r['outside_reader_match']) for r in acc)
assert diff < 0

morn = rows('interpretation_mornings.csv')
def m(measure, morning):
    return mean(float(r['value']) for r in morn if r['measure'] == measure and r['morning'] == str(morning))
like = [m('reads_like_the_copy_whose_accounts_it_slept_on', k) for k in (1, 2, 3, 4)]
assert all(0.30 <= x <= 0.34 + 1e-9 for x in like), like
assert r3(m('own_account_vs_sister_account_beyond_wording', 4)) == 0.001
outside = [m('own_account_vs_outside_reader', k) for k in (1, 2, 3, 4)]
assert outside[3] < outside[0] < 0 and r3(outside[3]) == -0.049, outside

print('own state: top three words hold 0.97 of it with its own summary shown, 0.20 without a summary, 0.94 with another run\'s')
print('stuck at the end: 6 of 16 with its own summary, 0 of 16 plain; "X was not X" in 22% of open passages, never in the 768 passages of lives without a state')
print('fresh passage: lens words with the state on and off share 5-18%')
print('sixteen histories: 0.98 and 0.97 of what a history adds is common to all of them; its own account matches it no better than an outside reader')
print('interpretation: reads like the copy whose accounts it slept on, +0.30 to +0.34 each morning; own account vs sister\'s on the fourth morning +0.001; outside reader ahead and more so each morning')
