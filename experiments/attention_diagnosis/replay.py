"""Refit the archived observer to seven families, then test on three held-out scenes."""
from pathlib import Path
import hashlib
import json
import numpy as np
from diagnosis import forks, ranked
from learn import load

HERE = Path(__file__).resolve().parent

def main():
    for path, entry in json.loads((HERE / 'sources.json').read_text()).items():
        if hashlib.sha256((HERE / path).read_bytes()).hexdigest() != entry['edition_sha256']:
            raise ValueError(f'Input differs from this edition: {path}')
    data = load(HERE / 'measurements')
    rows = forks(data)
    if len(rows) != 320:
        raise ValueError('Expected 320 matched starting conditions')
    expected = {'self_discredit': ('door',8,96), 'self_correct': ('wave',52,164)}
    for kind, (event, count, denominator) in expected.items():
        starts_correct = kind == 'self_discredit'
        possible = [r for r in rows if r['eligible'] and (r['first'] == r['lesion']) == starts_correct]
        found = [r for r in possible if r['kind'] == kind]
        chosen = ranked(rows,kind)
        assert len(found) == count and len(possible) == denominator and chosen['name'] == event
        print(f"{kind}: {count}/{denominator} eligible histories; selected family: {event}")
        second = data[(chosen['t'] - 1) % len(data)][chosen['order']]
        for branch in chosen['paths']:
            action = branch['trial']
            exact_error = [np.mean((np.array(second['acts'][action ^ fault]['receipt']) - branch['receipt'])**2) for fault in range(4)]
            exact = int(np.argmin(exact_error))
            assert exact == chosen['lesion'] and exact_error.count(min(exact_error)) == 1
            print(f"  action {action}: fitted estimate {branch['estimate']}, exact map {exact}")
        if event == 'door':
            assert [b['estimate'] for b in chosen['paths']] == [3,2,1,1]

if __name__ == '__main__':
    main()

