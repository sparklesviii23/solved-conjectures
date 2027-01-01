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
anchors = [1, 2, 4, 12, 30, 90, 244, 776, 2218, 6946, 20468, 64876, 195726, 619266, 1898940, 6043968]
require([r[-1] for r in rows] == anchors, 'sequence')
require(all(sum(r[:-1])==r[-1] for r in rows), 'row sums')

require(run('expand.cpp') == expected, 'inflation lists')
print('Monotone block expansion agrees in every initial-letter class.')
