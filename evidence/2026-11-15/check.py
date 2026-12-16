"""Recompute the headline numbers of the 15 November tables from the CSVs in this folder."""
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


def auc(scores, labels):
    pos = [s for s, y in zip(scores, labels) if y]
    neg = [s for s, y in zip(scores, labels) if not y]
    return sum((p > q) + 0.5 * (p == q) for p in pos for q in neg) / (len(pos) * len(neg))


held = rows('forecast_heldout.csv')
y = [r['outcome'] == 'REPEAT' for r in held]
a = {k: auc([float(r[k]) for r in held], y) for k in ('p_repeat_adapter', 'p_repeat_shuffled_adapter', 'p_repeat_outside_predictor')}
recorded = {r['forecaster']: float(r['area_under_curve']) for r in rows('forecast_heldout_recorded.csv')}
assert [round(recorded[k], 2) for k in ('own', 'external', 'plain', 'sham')] == [0.94, 0.90, 0.76, 0.64]
# probabilities were stored rounded to four decimals, so ties can move a recomputed area slightly
assert abs(a['p_repeat_adapter'] - recorded['own']) < 0.01 and abs(a['p_repeat_outside_predictor'] - recorded['external']) < 0.01
assert abs(a['p_repeat_shuffled_adapter'] - recorded['sham']) < 0.01
pairs = {}
for r in held:
    pairs.setdefault((r['life'], r['step']), {})[r['act']] = (float(r['p_repeat_adapter']), r['outcome'] == 'REPEAT')
ordered = [(v['own act'][0] > v['random word'][0]) == v['own act'][1] for v in pairs.values()
           if len(v) == 2 and v['own act'][1] != v['random word'][1]]
assert (sum(ordered), len(ordered)) == (15, 29)

day = rows('act_day_states.csv')
assert len(day) == 576
rep = [round(100 * mean(float(r[k]) >= 0.15 for r in day)) for k in ('repeated_triples_after_own_act', 'after_random_word_act', 'after_no_act')]
assert rep == [30, 32, 17], rep

lives = {}
for r in rows('lives_passages.csv'):
    lives.setdefault((r['experiment'], r['seed'], r['arm'], r['life']), []).append((int(r['step']), float(r['repeated_triples'])))
stuck = {}
for (e, s, arm_, l), v in lives.items():
    seq = [x for _, x in sorted(v)]
    stuck.setdefault((e, arm_), []).append(all(x >= 0.15 for x in seq[-5:]))
count = {k: (sum(v), len(v)) for k, v in stuck.items()}
assert count[('asked_before_acting', 'none')] == (7, 24)
for forecaster in ('own', 'sham', 'plain', 'external', 'warned', 'lesion'):
    assert count[('asked_before_acting', forecaster)][0] <= 1 and count[('asked_before_acting', forecaster)][1] == 24
assert count[('adapter_inside_qwen', 'own_all')] == (12, 24) and count[('adapter_inside_qwen', 'sham_all')] == (4, 24)

lang = rows('language_loop_passages.csv')
for d in '123':
    for arm_ in ('coupled', 'coupled_raw', 'yoked'):
        xs = [int(r['lines_differ_from_frozen_language']) for r in lang if r['day'] == d and r['arm'] == arm_ and r['lines_differ_from_frozen_language'] != '']
        assert 97 <= round(100 * mean(xs)) <= 99, (d, arm_, mean(xs))
per = {}
for r in lang:
    if r['day'] == '3' and r['arm'] in ('coupled', 'frozen') and int(r['step']) >= 3 and r['movement_in_own_direction'] != '':
        per.setdefault((r['arm'], r['life']), []).append(float(r['movement_in_own_direction']))
c = [mean(v) for (a_, l), v in per.items() if a_ == 'coupled']
f = [mean(v) for (a_, l), v in per.items() if a_ == 'frozen']
assert r3(mean(c) - mean(f)) == 0.003

print('forecast, held-out seed: adapter 0.94, outside predictor 0.90, plain Qwen 0.76, shuffled adapter 0.64 (recorded; recomputed within 0.01); own vs random act ordered 15 of 29')
print('the day: repetition after its own act 30%, a random word 32%, no act 17% (576 states)')
print('asked before acting: stuck 7 of 24 without, at most 1 of 24 with every forecaster; adapter inside Qwen 12 of 24 vs shuffled 4 of 24')
print('language: 97-99% of lines differ from the frozen language after retraining; last day own direction coupled minus frozen +0.003')
