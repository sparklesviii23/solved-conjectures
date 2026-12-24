"""Brute-force cross-check of r2_lib.decomposable on small cases."""
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r2_lib as L
# brute-force cross-check of decomposable on small cases
from itertools import product
def brute(a,t,n,E):
    objs=[]
    for b in sorted(t): objs += [b]*t[b]
    target=a*a-1; best=False
    def rec(i,u,nx,e,xi):
        nonlocal best
        if best: return
        if i==len(objs):
            if u==target and nx==n and e==E: best=True
            return
        b=objs[i]; k=0
        while u+k*b<=target and e+k*k<=E:
            isx = (b==a)
            rec(i+1,u+k*b,nx+(k if isx else 0),e+k*k,xi); k+=1
    rec(0,0,0,1,0); return best
import random
random.seed(1)
bad=0; cnt=0
for N in [3600,7200,10800]:
    for t in L.types_capped(N,22)[:12]:
        for a in t:
            if t[a]!=1 or a>12: continue
            for n in range(0,4):
                for E in range(1,14):
                    cnt+=1
                    if brute(a,t,n,E)!=L.decomposable(a,t,n,E): bad+=1; print("BAD",N,t,a,n,E)
print("checked",cnt,"bad",bad)
