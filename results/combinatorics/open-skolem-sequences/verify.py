"""Recompute the evidence in an isolated temporary directory."""
from pathlib import Path
from subprocess import check_call, check_output
from tempfile import TemporaryDirectory
import os
import sys

def require(test, detail):
    if not test:
        raise ValueError(detail)

def run(source):
    with TemporaryDirectory() as scratch:
        exe = Path(scratch) / 'check'
        check_call([os.environ.get('CXX','c++'), '-std=c++17', '-O3', source, '-o', str(exe)])
        return check_output([str(exe)], text=True)

expected = Path('breakdown.txt').read_text()
primary = run('count.cpp')
require(primary == expected, 'primary counts differ')
print(primary, end='', flush=True)

rows = [tuple(map(int,t.split())) for t in primary.splitlines()]
anchors = [1, 2, 4, 8, 20, 52, 146, 430, 1306, 4176, 13832, 47452, 169044, 619672, 2342256, 9087024, 36212612, 147697928, 616946648]
require([r[-1] for r in rows] == anchors, 'sequence')
require(all(sum(r[:-1])==r[-1] for r in rows), 'row sums')

# Process each possible arc length once. Each extension occupies a strictly
# larger integer mask, so descending index order excludes reuse of a length.
def by_length(n):
    limit = 1 << n
    states = [0]*limit
    states[0] = 1
    for d in range(n-1,0,-1):
        possible = (1 << (n-d))-1
        for mask in range(limit-1,-1,-1):
            t = states[mask]
            if t:
                starts = possible & ~(mask | (mask>>d))
                while starts:
                    b = starts & -starts
                    states[mask + b + (b<<d)] += t
                    starts ^= b
    profile = [0]*(1+n//2)
    for mask,t in enumerate(states):
        profile[mask.bit_count()//2] += t
    return tuple(profile)

for n,row in enumerate(rows,1):
    require(by_length(n) == row[:-1], ('pair profile',n))
print('All 19 pair profiles agree with decreasing-length enumeration.')
