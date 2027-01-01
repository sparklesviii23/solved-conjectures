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
anchors = [1, 2, 6, 9, 56, 23, 399, 442, 2220, 2386, 71577, 22001, 1179483, 1156519, 4975079, 15034842]
require([r[-1] for r in rows] == anchors, 'sequence')
require(all(sum(r[:-1])==r[-1] for r in rows), 'row sums')

require(run('parity.cpp') == '\n'.join(primary.splitlines()[-1:])+'\n', 'independent classes')
print('Independent check by parity.cpp agrees in every class.')
