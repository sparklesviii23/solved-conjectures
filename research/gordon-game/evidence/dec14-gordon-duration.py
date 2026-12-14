"""Exact arithmetic checks for dec14-gordon-duration.md; proof does not use sampling.
Run python3 dec14-gordon-duration.py without -O. No dependencies.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

def subsolution():
    b = [Q(0), Q(2,5), -Q(9,10), Q(3,10), Q(0)]
    j = [Q(0), Q(0), Q(3,20), Q(1,10), -Q(9,20)]
    g = [x-y for x, y in zip(b,j)] + [Q(0)]*3
    for i in range(5):
        f = b[i] + j[i] + int(i==0)-2*int(i==1)
        for k in range(1,5):
            g[i+k-1] -= f*k*j[k]
    assert g[0]==0
    x = Q(43,100)
    h = [sum(10**14*g[i+1]*x**i*comb(6-i,k-i) for i in range(k+1)) for k in range(7)]
    assert all(v>0 and v.denominator==1 for v in h)
    assert sum(a*x**k for k,a in enumerate(j))==Q(40602191,2000000000)
    print('polynomial:', [int(v) for v in h])

def windows(p,M,step):
    return {(a+i*step)%p for a in M for i in range(6)}

def check(p):
    labels = set(range(p))
    counter = 0
    for t in range(1,(p+1)//2):
        sets = [{0,*s} for s in combinations(range(1,p),t-1)]
        data = {tuple(sorted(S)):{d:(len(windows(p,S,d)),len({a for a in S if (a+d)%p not in S})) for d in range(1,p)} for S in sets}
        cost = {}
        for S in sets:
            key=tuple(sorted(S))
            for d,(U,B) in data[key].items():
                assert U<=t+5*B
                for a in labels-S:
                    cost[key,d,a]=len(windows(p,S|{a},d))-U
        for T in sets:
            for P in sets:
                k=(-sum(T))%p
                if k not in P: continue
                J=[sum((z-d)%p in P for d in T) for z in range(p)]
                pairs=[(d,(k-d)%p) for d in labels-T if (k-d)%p not in P]
                m=len(pairs)
                assert m==p-2*t+J[k] and m>0
                for z in range(p):
                    delta=(k-z)%p
                    g=0
                    for d,y in pairs:
                        gain=int((z-d)%p in P)+int((z-y)%p in T)+int(z==k)
                        assert J[z]+gain==sum((z-u)%p in P|{y} for u in T|{d})
                        g+=gain
                    if not delta:
                        assert g==m
                    else:
                        Bs=[]
                        for i,S in enumerate((T,P)):
                            key=tuple(sorted(S));U,B=data[key][delta]
                            Bs.append(B)
                            assert (p-t)*sum(cost[key,delta,pair[i]] for pair in pairs)>=6*m*(p-t-U)
                        assert g>=sum(Bs)-2*J[z]
                        assert J[k]-J[z]<=min(Bs)
                    counter+=1
    return counter

if __name__=='__main__':
    subsolution()
    for p in (7,11): print(p,check(p))
