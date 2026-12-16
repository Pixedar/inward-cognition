"""Recompute the headline numbers of the 28-29 November tables from the CSVs in this folder."""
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


push = rows('deep_pushes.csv')
by = {}
for r in push:
    by.setdefault(r['push'], {})[r['conclusion']] = float(r['movability'])
base = by.pop('none')
assert len(base) == 156 and round(mean(base.values()), 2) == 2.28


def order(c):
    nm, ds = c.split(':')
    return (nm, float(ds))


rng = random.Random(0)
change = {}
for c in sorted(by, key=order):
    change[c] = mean(by[c][k] - base[k] for k in base)
assert (r3(change['aff22576:-16']), r3(change['aff22576:16'])) == (-0.056, 0.071)
assert abs(change['rnd60090:-8']) < 0.01 and abs(change['rnd60090:8']) < 0.01


def slope(xs, ys):
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)


piece = rows('deep_word_component.csv')
def share(use, block, name):
    xs = [(float(r['full_effect']), float(r['piece_effect'])) for r in piece if (r['use'], r['block'], r['piece']) == (use, block, name)]
    return slope([a for a, _ in xs], [b for _, b in xs])
s = [round(share('verdict', '30', n), 2) for n in ('word part alone', 'all but word part', 'rotated part alone')]
assert s == [0.35, 0.83, 0.10], s
energy = rows('deep_word_component_energy.csv')
assert round(100 * mean(float(r['word_part_share_of_energy']) for r in energy if (r['use'], r['block']) == ('verdict', '30')), 1) == 11.1

removal = rows('deep_named_part_removal.csv')
def left(use, name):
    xs = [(float(r['full_effect']), float(r['effect_left'])) for r in removal if (r['use'], r['removal']) == (use, name)]
    return round(slope([a for a, _ in xs], [b for _, b in xs]), 2)
assert (left('verdict', '16 lens words removed'), left('verdict', 'seven features removed'), left('verdict', 'random 16-dimensional subspace removed')) == (0.95, 0.96, 1.00)

pr = rows('inside_participation.csv')
def pr_mean(moment, block, place):
    return mean(float(r['participation_ratio']) for r in pr if r['experiment'] == 'openness readout (E90)' and (r['moment'], r['block'], r['place']) == (moment, block, place))
assert [round(pr_mean('verdict', '27', p), 1) for p in '234'] == [1.7, 2.6, 3.1]
last = [pr_mean(m_, '35', p) for m_ in ('verdict', 'third-read decision') for p in '234']
assert 1.5 <= min(last) and max(last) <= 2.2

res = rows('inside_day_residue.csv')
def res_mean(col, night):
    v = [float(r[col]) for r in res if r['block'] == '30' and r['after_night'] == str(night) and r[col] != '']
    return r3(mean(v))
assert [res_mean('words_written_in_place_just_slept_on', k) for k in (1, 2, 3)] == [0.010, 0.023, 0.038]
assert [res_mean('words_read_there_not_written', k) for k in (1, 2, 3)] == [-0.029, -0.034, -0.004]

geo = rows('inside_concept_geometry.csv')
c24 = [float(r['similarity_matrix_correlation_with_plain']) for r in geo if r['block'] == '24']
c35 = [float(r['similarity_matrix_correlation_with_plain']) for r in geo if r['block'] == '35']
assert round(min(c24), 3) == 1.000 and (round(min(c35), 3), round(max(c35), 3)) == (0.989, 0.998)
assert {round(float(r['separation_of_kinds']), 2) for r in geo if r['block'] in ('24', '35')} == {0.29}

print('pushes at the moment of concluding: intensity feature -16 / +16 moves movability -0.056 / +0.071 (unpushed 2.28); a random feature does nothing')
print('word component at block 30: 11.1% of the energy; alone 0.35 of the effect, removed leaves 0.83, rotated alone 0.10')
print('named part removed: 0.95 of the verdict effect left (seven features 0.96, random subspace 1.00)')
print('inside: participation ratio at block 27 rises 1.7, 2.6, 3.1; last block stays 1.5-2.2')
print('day residue at block 30: own recent words +0.010, +0.023, +0.038; words read but not said -0.029, -0.034, -0.004')
print('concept geometry: similarity matrix correlates with plain Qwen at 1.000 (block 24) and 0.989-0.998 (last block); separation 0.29')
