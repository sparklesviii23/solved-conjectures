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

# An odd-only byte sieve, then doubling blocks on arbitrary precision integers.
from math import gcd, isqrt

def odd_sieve(n):
    flags = bytearray([1])*(n//2)
    flags[0] = 0
    for p in range(3,isqrt(n)+1,2):
        if flags[p//2]:
            start = p*p//2
            flags[start::p] = bytes((len(flags)-start+p-1)//p)
    return flags

def via_doubling(flags, n):
    counts = {}
    for r in range(1,210,2):
        if gcd(r,210) != 1:
            continue
        row = flags[r//2:n//2:105]
        p = int(row[::-1].translate(bytes.maketrans(b'\x00\x01',b'01')),2)
        value = 0
        for d in range(1,(p.bit_length()-1)//7+1):
            pairs = p & (p>>d)
            runs = pairs & (pairs>>(2*d))
            value += (runs & (runs>>(4*d))).bit_count()
        counts[r] = value
    return counts

flags = odd_sieve(10**8)
require(sum(flags)+1 == 5761455, 'prime sieve')
for k,target in enumerate((8,243,5222,140667),4):
    got = sum(via_doubling(flags,10**k).values())
    require(got == target, ('OEIS check', k, got))
    print('10^%s'%k,got,flush=True)
rows = expected.splitlines()
ref = dict(tuple(map(int,line.split())) for line in rows[:-1])
actual = via_doubling(flags,10**8)
require(actual == ref, 'wheel classes disagree')
require(sum(actual.values()) == 4513153 and rows[-1] == 'total 4513153', 'total')
print('Independent binary doubling agrees on all 48 classes.')
