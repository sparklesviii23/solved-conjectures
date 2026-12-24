import sys
from math import gcd
cases=[]
for n in range(4,11):
    for m in range(2,n):
        d=gcd(n,m)
        if d<3: continue   # bound d-1 <= 1 is trivially true for depth>=? keep only informative cases
        for t in range(1,4):
            cases.append((n,m,t,d))
print('LIB "homolog.lib";')
for n,m,t,d in cases:
    vs=','.join(f'x({i})' for i in range(1,n+1))
    gens=[]
    for s in range(n):
        gens.append('*'.join(f'x({(s+i)%n+1})' for i in range(m)))
    print(f'ring r{n}_{m}_{t}=0,(x(1..{n})),dp; ideal J={",".join(gens)}; ideal Jt=J^{t}; int dp=depth(module(std(Jt)),); ')
