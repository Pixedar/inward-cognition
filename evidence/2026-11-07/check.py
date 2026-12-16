"""Recompute the headline numbers of the 6-7 November tables from the CSVs in this folder."""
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


held = rows('selfreport_heldout.csv')
assert [r3(mean(float(r[k]) for r in held)) for k in ('untrained', 'adapter', 'adapter_shuffled_targets')] == [0.001, 0.680, 0.282]

loop = rows('selfreport_loop_rounds.csv')
changing = [round(100 * (1 - float(r['words_kept_from_previous_round']))) for r in loop]
assert changing == [25, 20, 18, 17, 12, 10, 9, 8], changing
assert round(100 * float(loop[-1]['words_kept_from_start'])) == 39
assert all(0.69 <= float(r['report_vs_learned_readings']) <= 0.73 for r in loop)
per_text = rows('selfreport_loop_heldout.csv')
for rnd, (learned, present) in {'8': (0.726, 0.737)}.items():
    xs = [r for r in per_text if r['round'] == rnd]
    assert (r3(mean(float(r['report_vs_learned_readings']) for r in xs)), r3(mean(float(r['report_vs_present_readings']) for r in xs))) == (learned, present)
for rnd in '1234':
    xs = [r for r in per_text if r['round'] == rnd]
    assert mean(float(r['report_vs_learned_readings']) for r in xs) > mean(float(r['report_vs_present_readings']) for r in xs)

told = rows('observer_told.csv')
lives = {}
for r in told:
    lives.setdefault((r['seed'], r['life'], r['arm']), []).append(int(r['pushes_a_listed_word']))
arm = {}
for (s, l, a), v in lives.items():
    arm.setdefault(a, []).append(mean(v))
share = {a: round(100 * mean(v), 1) for a, v in arm.items()}
assert {a: len(v) for a, v in arm.items()} == {'act_told': 24, 'act_judge': 24, 'told_only': 24, 'act_told_other': 24}
assert (round(share['act_told']), share['act_judge'], round(share['told_only']), round(share['act_told_other'])) == (8, 0.5, 7, 10), share

weighting = rows('observer_weighting.csv')
by = {}
for r in weighting:
    by.setdefault(r['arm'], []).append(float(r['share_of_plain_list_kept']))
kept = {a: round(mean(v), 2) for a, v in by.items()}
assert kept == {'module': 0.67, 'module_alt': 0.65, 'module_frozen': 0.67, 'module_shuffled': 0.66}, kept

print('self-report: untrained 0.001, adapter 0.68, shuffled targets 0.28 on 400 new texts')
print('loop: words changing per round 25, 20, 18, 17, 12, 10, 9, 8%; 39% of the original words left; round 8 fits present 0.737 vs learned 0.726')
print('observer told: pushes a listed word 8% (told, acted), 0.5% (not told), 7% (told, never acted), 10% (another module\'s words)')
print('observer weighting: about two thirds of the plain list kept, as with shuffled or frozen weights')
