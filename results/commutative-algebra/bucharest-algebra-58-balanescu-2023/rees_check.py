#!/usr/bin/env python3
"""Sanity check of the structural chain for small (n,m): Rees algebra R(J) and gr_J(S) are
Cohen-Macaulay, and the fiber cone has dimension n-d+1.

R(J) = K[x_1..x_n, y_1..y_n]/P, P = ker(y_j -> s*u_j), u_j the j-th generator of J_{n,m}.
gr_J(S) = R(J)/J R(J) = K[x,y]/(P + J).  F(J) = R(J)/(x) R(J) = K[x,y]/(P + (x)).
Report: dim, depth (= 2n - pd) for each; CM iff depth = dim.
Usage: python3 -I rees_check.py "n,m n,m ..." TIMEOUT
"""
import sys, subprocess, tempfile, os
from math import gcd

cases = [tuple(map(int, c.split(','))) for c in sys.argv[1].split()]
TO = int(sys.argv[2])

def script2(n, m):
    gens = ['*'.join(f'x({(s+i) % n + 1})' for i in range(m)) for s in range(n)]
    Q = ','.join(f'y({j+1})-s*{g}' for j, g in enumerate(gens))
    J = ','.join(gens)
    xs = ','.join(f'x({i})' for i in range(1, n+1))
    return f'''LIB "elim.lib";
ring B=32003,(s,x(1..{n}),y(1..{n})),dp;
ideal Q={Q};
ideal P=eliminate(Q,s);
ring C=32003,(x(1..{n}),y(1..{n})),dp;
ideal P=imap(B,P);
proc dep(ideal I){{ resolution L=mres(I,0); int k; int pd=0; for(k=1;k<=size(L);k++){{ if(size(L[k])>0){{pd=k;}} }} return({2*n}-pd); }}
ideal P0=std(P);
ideal G=std(P+ideal({J}));
ideal Fb=std(P+ideal({xs}));
print("REES dim "+string(dim(P0))+" depth "+string(dep(P0)));
print("GR dim "+string(dim(G))+" depth "+string(dep(G)));
print("FIBER dim "+string(dim(Fb)));
quit;
'''

tmp = tempfile.mkdtemp()
for n, m in cases:
    f = os.path.join(tmp, 'r.sing'); open(f, 'w').write(script2(n, m))
    try:
        out = subprocess.run(['Singular', '-q', f], capture_output=True, text=True, timeout=TO).stdout
        print(f'n={n} m={m} d={gcd(n,m)} expected: Rees dim {n+1}, gr dim {n}, fiber dim {n-gcd(n,m)+1} ::', ' | '.join(out.split('\n')).strip(), flush=True)
    except subprocess.TimeoutExpired:
        print(f'n={n} m={m} TIMEOUT', flush=True)
