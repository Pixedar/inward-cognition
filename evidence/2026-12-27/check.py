"""Recompute the numbers of 'Same thoughts, different futures' from the CSVs in this folder. Standard library only."""
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import mean, median, stdev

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


def correlation(x, y):
    a, b = mean(x), mean(y)
    return sum((p - a) * (q - b) for p, q in zip(x, y)) / (sum((p - a) ** 2 for p in x) * sum((q - b) ** 2 for q in y)) ** .5


one = rows('one_lesson.csv')


def after(state, copy, limit='', lesson='false', group=None):
    """Own way of reading after one lesson, one value per reader."""
    return {(r['group'], r['reader']): float(r['own_way_after']) for r in one
            if (r['state'], r['copy'], r['limit'], r['lesson']) == (state, copy, limit, lesson) and group in (None, r['group'])}


# the copies compute the same function
same = rows('same_function.csv')
assert max(float(r['largest_weight_difference_share']) for r in same if r['largest_weight_difference_share']) < 2e-7
typical = [float(r[k]) for r in same if r['copy'] != 'rotated' and r['typical_difference_scenes'] for k in ('typical_difference_scenes', 'typical_difference_itself')]
rounding = [float(r[k]) for r in same if r['copy'] == 'rotated' for k in ('typical_difference_scenes', 'typical_difference_itself')]
assert round(mean(typical), 2) == round(mean(rounding), 2) == 0.13 or abs(mean(typical) - mean(rounding)) < .006
print(f'same function: products agree within 2 parts in 10 million; typical difference of an answer {mean(typical):.3f} log-odds, {mean(rounding):.3f} for a mere rotation')

# one false lesson
table = {}
for state in ('never_told', 'told'):
    for copy, limit in (('open', '10'), ('open', '3'), ('as trained', ''), ('even split', ''), ('steady', '3'), ('steady', '10'), ('contrary', '3'), ('contrary', '10')):
        v = after(state, copy, limit)
        table[state, copy, limit] = (round(median(v.values()), 2), len(v))
        print(f'false lesson, {state:10s} {copy:10s} {limit:2s}: {median(v.values()):+.2f} (median of {len(v)})')
assert table['never_told', 'open', '10'] == (-1.17, 16) and table['told', 'open', '10'] == (-1.48, 16)
assert table['never_told', 'contrary', '10'][0] == 3.0 and table['told', 'contrary', '10'][0] == 2.03
assert table['never_told', 'as trained', ''][0] == 0.93 and table['told', 'as trained', ''][0] == 0.25
assert table['never_told', 'steady', '3'][0] == 1.11 and table['told', 'steady', '3'][0] == 1.03
assert all(v < 0 for s in ('never_told', 'told') for v in after(s, 'open', '10').values())
says = [float(r['says_after']) for r in one if r['lesson'] == 'false']
assert abs(median(says) + 1) < .02
for state, wanted in (('never_told', 32), ('told', 31)):
    lo, mid, hi = after(state, 'open', '3'), after(state, 'as trained'), after(state, 'contrary', '10')
    in_order = sum(lo[k] < mid[k] < hi[k] for k in mid)
    apart = median(hi[k] - lo[k] for k in mid)
    assert in_order == wanted
    print(f'{state}: open < as trained < contrary in {in_order} of 32 readers; copies of one reader end {apart:.1f} apart (median), different readers as trained spread by {stdev(mid.values()):.2f}')
true = median(after('never_told', 'contrary', '10', 'true').values()), median(after('never_told', 'open', '3', 'true').values())
grown = median(after('never_told', 'as trained', '', 'true').values())
o_, g_, c_ = (after('never_told', *k, 'true') for k in (('open', '3'), ('as trained', ''), ('contrary', '10')))
assert all(c_[k] < g_[k] < o_[k] for k in g_) and len(g_) == 32
assert (round(true[0], 2), round(true[1], 2), round(grown, 2)) == (-.13, 2.36, 1.45)
print(f'one true lesson, never told: open {true[1]:+.2f}, as trained {grown:+.2f}, contrary {true[0]:+.2f}')

# the forecast from first derivatives, and copies drawn at random
fc = [(float(r['forecast_change']), float(r['own_way_after']) - float(r['own_way_before'])) for r in one if r['forecast_change']]
print(f'calculated against measured change: r {correlation(*zip(*fc)):.2f} (n {len(fc)})')
rnd = rows('random_copies.csv')
for limit in ('3', '10'):
    print(f"random copies within {limit}: spread of the calculated effect inside a reader {mean(float(r['sd_forecast']) for r in rnd if r['limit'] == limit):.2f}")
signs = [(float(r['own_way_after']) - float(r['own_way_before']), float(r['notices'])) for r in one if r['lesson'] == 'true' and r['notices']]
signs = [a * b > 0 for a, b in signs if abs(a) > .1 and abs(b) > .1]
assert (sum(signs), len(signs)) == (254, 267)
print('what a true lesson does and what the copy notices of its own changes have the same sign in 254 of 267 cases')

# nothing but the truth, six evenings
six = rows('six_evenings.csv')
last = lambda copy, limit: [float(r['own_way']) for r in six if (r['copy'], r['limit'], r['truth_told'], r['evening']) == (copy, limit, 'its own', '6')]
ends = {k: round(median(last(*k)), 2) for k in (('open', '3'), ('as trained', ''), ('contrary', '3'), ('contrary', '10'))}
assert ends == {('open', '3'): 5.39, ('as trained', ''): 1.75, ('contrary', '3'): .81, ('contrary', '10'): .38}
print('six evenings of truth:', ', '.join(f"{' '.join(k).strip()} {v:.2f}" for k, v in ends.items()))

# what the first small lesson tells about the next
tell = rows('first_lesson_tells.csv')
r_ = correlation([float(r['change_by_first_small_lesson']) for r in tell], [float(r['forecast_false_lesson_after']) for r in tell])
assert round(r_, 2) == -.97 and len(tell) == 80
print(f'first small lesson against the calculated effect of the next false one: r {r_:.2f} (80 cases, 16 readers)')

# nights of fading
fade = rows('fading_lessons.csv')
for copy in ('as trained', 'steady'):
    assert round(median(float(r['own_way_after_false_lesson']) for r in fade if r['copy'] == copy), 2) == .74
night = rows('fading_forecast.csv')
at = lambda copy, limit, n: median(float(r['forecast_false_lesson']) for r in night if (r['copy'], r['limit'], r['night']) == (copy, limit, str(n)))
for copy, limit in (('as trained', ''), ('open', '3'), ('steady', '10'), ('contrary', '10')):
    print(f'fading, calculated effect of the false lesson, {copy} {limit}: night 0 {at(copy, limit, 0):+.2f}, night 40 {at(copy, limit, 40):+.2f}')
print('after forty nights the false lesson leaves the reader as trained and the steady copy at 0.74 each')
