#!/usr/bin/env python3
"""Compute depth(S/J_{n,m}^t) with Singular (char 32003 and char 0) via projective dimension.

J_{n,m} = (x_i x_{i+1} ... x_{i+m-1} : i = 1..n), indices mod n, S = K[x_1..x_n].
depth(S/I) = n - pd(S/I) (Auslander-Buchsbaum), pd from a minimal free resolution (mres).

Usage: python3 -I depth_table.py NMAX TMAX CHAR TIMEOUT_SEC > log
Prints one line per (n,m,t): n m d t depth bound(d-1) OK/FAIL, or TIMEOUT.
"""
import sys, subprocess, os, tempfile
from math import gcd

NMAX = int(sys.argv[1]); TMAX = int(sys.argv[2]); CH = int(sys.argv[3]); TO = int(sys.argv[4])
NMIN = int(sys.argv[5]) if len(sys.argv) > 5 else 3

def script(n, m, t):
    gens = ','.join('*'.join(f'x({(s+i) % n + 1})' for i in range(m)) for s in range(n))
    return f'''ring r={CH},(x(1..{n})),dp;
ideal J={gens};
ideal I=J^{t};
resolution L=mres(I,0);
int k; int pd=0; for(k=1;k<=size(L);k++){{ if(size(L[k])>0){{pd=k;}} }}
print("RES "+string({n}-pd));
quit;
'''

tmpdir = tempfile.mkdtemp()
for n in range(NMIN, NMAX + 1):
    for m in range(2, n):
        d = gcd(n, m)
        skip = False
        for t in range(1, TMAX + 1):
            if skip:
                print(n, m, d, t, 'SKIP(previous timeout)', flush=True); continue
            f = os.path.join(tmpdir, 'c.sing')
            open(f, 'w').write(script(n, m, t))
            try:
                out = subprocess.run(['Singular', '-q', f], capture_output=True,
                                     text=True, timeout=TO).stdout
                dep = int(out.split('RES ')[1].split()[0])
                print(n, m, d, t, dep, d - 1, 'OK' if dep >= d - 1 else 'FAIL', flush=True)
            except subprocess.TimeoutExpired:
                print(n, m, d, t, 'TIMEOUT', flush=True); skip = True
