"""Recompute the tabulated values and check the recursion on small uncompressed games."""
import concurrent.futures
import functools
from pathlib import Path
import re
import subprocess
import sys


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def mex(a):
    s = set(a)
    return next(i for i in range(len(s) + 1) if i not in s)


def brute(n):
    divisors = [sum(1 << (j - 2) for j in range(2, i+1) if i % j == 0)
                for i in range(2, n+1)]
    @functools.lru_cache(None)
    def g(s):
        return mex(g(s & ~d) for i, d in enumerate(divisors) if s >> i & 1)
    return [g(((1 << (n-1))-1) & ~d) for d in divisors]


def evaluate(n):
    text = subprocess.check_output([sys.argv[1], str(n)], text=True)
    lines = text.splitlines()
    rows = [tuple(map(int, x.split())) for x in lines[:-1]]
    require([(a,b) for a,b,_ in rows] == [(n,x) for x in range(2,n+1)], n)
    opt = [v for _,_,v in rows]
    g = mex(opt)
    require(min(opt) >= 0 and lines[-1].startswith(f'n={n} G={g} '), lines[-1])
    if n <= 24:
        require(brute(n) == opt, n)
    if n >= 126:
        require(text == ''.join(line for line in expected if
                                line.startswith((f'{n} ',f'n={n} '))), n)
        if n < 130:
            x = [36,96,112,112][n-126]
            require(opt[x-2] == 0, (n,x))
        else:
            require(len(opt)==129 and min(opt)>0 and g==0, n)
    return g,lines[-1],opt


expected = Path('values.txt').read_text().splitlines(keepends=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    jobs = {n:pool.submit(evaluate,n) for n in [130,129,128,127,126,125,116]+list(range(8,86))}
    results = {n:j.result() for n,j in jobs.items()}
losing = sorted(n for n,v in results.items() if not v[0])
require(losing == [28,34,35,66,74,84,116,125,130], losing)
print('All opening values agree with direct minimax at maxima 8 through 24.')
print('All losing positions from 8 through 85:', losing[:6])
for n in [116,125,126,127,128,129,130]:
    g,summary,options = results[n]
    print(summary,'winning moves', [i for i,v in enumerate(options,2) if v==0])
print('All 129 opening values at n=130 are positive.')
