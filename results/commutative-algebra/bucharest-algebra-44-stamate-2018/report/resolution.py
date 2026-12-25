#!/usr/bin/env python3
"""Evaluate the differential formulas over Q. Use --maps for explicit output."""
from fractions import Fraction as F
from collections import Counter
from itertools import product,combinations
from math import gcd
from pathlib import Path
from runpy import run_path
import sys
lib=run_path(Path(__file__).with_name('check.py'))
triple,apery=lib['triple'],lib['apery']
zero=(0,0,0,0)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def merge(v,w,a=zero,m=1):
    for (r,b),z in w.items():
        key=(r,add(a,b))
        v[key]=v.get(key,0)+z*m
        if not v[key]:del v[key]
    return v
def compose(A,v):
    ans={}
    for (i,u),n in v.items():merge(ans,A[i],u,n)
    return ans
def resolve(gs):
    m,u,v,w=sorted(gs)
    D=gcd(u,v,w)
    x,y,z,a,d,b,c,r,s=triple(u//D,v//D,w//D)
    weights=(m,D*x,D*y,D*z)
    def deg(t):return sum(u*v for u,v in zip(weights,t))
    R={(i,j) for i in range(a) for j in range(d) if i<a-c or j<d-b}
    vals=apery(m,weights[1:])
    E={}
    for val in vals:
        for i,j in R:
            e,rem=divmod(val//D-i*y-j*z,x)
            if rem==0 and e>=0:
                E[val]=(e,i,j)
                break
        assert val in E
    labelset=set(E.values())
    lead=[]
    def pair(lhs,rhs):
        assert deg(lhs)==deg(rhs)
        lead.append({(0,lhs):F(1),(0,rhs):F(-1)})
    pair((0,0,a,0),(0,r,0,b))
    pair((0,0,0,d),(0,s,c,0))
    pair((0,0,a-c,d-b),(0,r+s,0,0))
    frontier={add(t,u) for t in labelset for u in [(1,0,0),(0,1,0),(0,0,1)]}
    for t in sorted(frontier-labelset):
        if t[1:] not in R:continue
        if any(t[i] and sub(t,u) not in labelset for i,u in enumerate([(1,0,0),(0,1,0),(0,0,1)])):continue
        g=deg((0,)+t); target=vals[g%m]
        assert g>target
        pair((0,)+t,((g-target)//m,)+E[target])
    matrices=[None,dict(enumerate(lead))]
    shifts=[{0:0}]
    key=lambda t:(deg(t[1]),-t[1][0],-t[1][1],t[1][2 if r==0 else 3])
    for step in range(1,5):
        G=matrices[step]
        lt={i:max(g,key=key) for i,g in G.items()}
        assert all(g[lt[i]]==1 for i,g in G.items())
        shifts.append({i:deg(a)+shifts[-1][j] for i,(j,a) in lt.items()})
        assert all(shifts[-1][i]==deg(a)+shifts[-2][j] for i,g in G.items() for j,a in g)
        if step==4:break
        def newkey(t,lt=lt,prev=key):
            j,u=t
            i,a=lt[j]
            return prev((i,add(a,u))),j
        syz={}
        for i in G:
            for j in range(i):
                if lt[i][0]!=lt[j][0]:continue
                a,b=lt[i][1],lt[j][1]
                lcm=tuple(map(max,a,b))
                u,v=sub(lcm,a),sub(lcm,b)
                f={(i,u):F(1),(j,v):F(-1)}
                cur=compose(G,f)
                while cur:
                    t=max(cur,key=key)
                    for k,(row,mn) in lt.items():
                        diff=sub(t[1],mn)
                        if row==t[0] and min(diff)>=0:
                            merge(f,{(k,diff):F(1)},m=-cur[t])
                            merge(cur,G[k],diff,-cur[t]);break
                    else:raise AssertionError('unreduced syzygy')
                assert not compose(G,f) and max(f,key=newkey)==(i,u)
                syz[len(syz)]=f
        key=newkey
        matrices.append(syz)
    def unit():
        for level in range(1,5):
            mat=matrices[level]
            for i in shifts[level-1]:
                for j,col in mat.items():
                    if (i,zero) in col:return level,i,j
    while (pivot:=unit()):
        step,i,j=pivot
        A=matrices[step]
        col=A.pop(j)
        factor=col[i,zero]
        for w in A.values():
            for (row,mn),coeff in list(w.items()):
                if row==i:merge(w,col,mn,-coeff/factor)
            assert all(row!=i for row,mn in w)
        if step>1:matrices[step-1].pop(i)
        if step<4:
            for w in matrices[step+1].values():
                for label in list(w):
                    if label[0]==j:del w[label]
        del shifts[step][j],shifts[step-1][i]
    assert not any(matrices[4].values())
    for step in range(1,4):
        for j,col in matrices[step].items():
            assert all(mn!=zero and shifts[step-1][row]+deg(mn)==shifts[step][j] for row,mn in col)
            if step>1:assert not compose(matrices[step-1],col)
    numer=Counter()
    for i,ds in enumerate(shifts[:4]):
        for n in ds.values():numer[n]+=(-1)**i
    for i in range(4):
        for tup in combinations(weights[1:],i):
            for n in vals:numer[sum(tup)+n]-=(-1)**i
    assert not any(numer.values())
    print('weights',weights,'Betti',tuple(map(len,shifts[:4])),'shifts',[list(t.values()) for t in shifts[1:4]])
    if '--maps' in sys.argv:
        for step in range(1,4):
            for idx,col in enumerate(matrices[step].values()):
                print('d',step,'column',idx+1)
                for (i,mn),val in sorted(col.items()):
                    print('  row',list(shifts[step-1]).index(i)+1,'coefficient',val,'QXYZ exponents',mn)
for gs in [(8,12,18,27),(4,5,6,7),(24,33,43,77),(14,20,45,53),(6,13,20,47),(13,25,27,62),(4,6,9,11)]:
    resolve(gs)
