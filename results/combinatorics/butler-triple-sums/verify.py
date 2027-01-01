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
anchors = [3, 3, 36, 76, 690, 2996, 22368, 147472, 1284653, 11006509, 107052558, 1088260443]
require([r[-1] for r in rows] == anchors, 'sequence')
require(all(sum(r[:-1])==r[-1] for r in rows), 'row sums')

require(run('join.cpp') == '\n'.join(primary.splitlines()[-2:])+'\n', 'independent classes')
print('Independent check by join.cpp agrees in every class.')
