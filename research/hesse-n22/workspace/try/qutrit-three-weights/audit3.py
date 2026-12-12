"""Verify direct global cancellations with rational real and complex columns."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify3 import *
from copy import deepcopy
from math import prod
from itertools import combinations
from functools import lru_cache
class C:
    __slots__=('a','b')
    def __init__(self,a,b=0):self.a=F(a);self.b=F(b)
    def __add__(self,z):
        if not isinstance(z,C):return C(self.a+z,self.b)
        return C(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __mul__(self,z):
        if not isinstance(z,C):return C(self.a*z,self.b*z)
        return C(self.a*z.a-self.b*z.b,self.b*z.a+self.a*z.b)
    __rmul__=__mul__
    def __neg__(self):return C(-self.a,-self.b)
    def conj(self):return C(self.a,-self.b)
    def real(self):
        assert self.b==0
        return self.a
def dot(x,y):return sum(u.conj()*v for u,v in zip(x,y))
def frame():
    V=[];B=[];p=[]
    for i,((a,b,c),(r,s,t)) in enumerate([((3,4,5),(5,12,13)),((8,15,17),(7,24,25)),((12,35,37),(20,21,29))]):
        rays=[C(1),C(-F(a,c),F(b,c)),C(-F(r,t),-F(s,t))]
        pp=[a*s+r*b,c*s,b*t]
        assert sum(u*v for u,v in zip(rays,pp)).real()==0
        for phase,q in zip(rays,pp):
            x=[C(0),C(F(3,5)),phase*F(4,5)]
            y=[C(F(5,13)),C(-F(48,65)),phase*F(36,65)]
            V.append(x[i:]+x[:i])
            B.append(y[i:]+y[:i])
            p.append(F(q,3*sum(pp)))
    return V,p,B,[F(2+k*k,7) for k in range(9)]
def padded():
    sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"qutrit-anchor-lift"))
    import audit2
    v,p,b,s=audit2.frame(6)
    return [[C(u) for u in row] for row in v],p,[[C(u) for u in row] for row in b],s
def evaluate(t,c,h):
    @lru_cache(None)
    def factor(k):
        x=C(1)
        for t in h:
            for j in range(k%16):x=x*t
            k//=16
        assert k==0
        return x
    def poly(a):return sum((factor(k)*v for k,v in a.items()),C(0))
    total=poly(t[1])
    for (s,m),op in zip(c,t[0][1]):
        total+=s*(poly(op.c)+sum(poly(p)*m[i]*m[j].conj() for (i,j),p in op.B.items()))
    return total.real()
def check_frame(data,gen):
    V,p,B,s=gen()
    assert all(dot(x,x).real()==dot(y,y).real()==1 and dot(x,y).real()==0 for x,y in zip(V,B))
    assert all(sum(z*x[i]*x[j].conj() for z,x in zip(p,V)).real()==F(i==j,3) for i in base for j in base)
    mean=sum(u*v for u,v in zip(p,s));s=[z/mean for z in s]
    g=base3(data);total=F(0)
    for ind in combinations(range(9),3):
        h=[dot(V[ind[i]],V[ind[j]]) for i,j in [(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]]
        for r in perms:
            # One evaluation for each distinct arrangement of an exponent tuple.
            for e in E:
                f=[0]*3
                for i,j in enumerate(r):f[j]=e[i]
                if r!=min(a for a in perms if all(f[a[i]]==e[i] for i in base)):continue
                l=[ind[i] for i in r]
                c=[(s[i],[dot(B[i],V[j]) for j in l]) for i in l]
                h0=[dot(V[l[i]],V[l[j]]) for i,j in [(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]]
                t=evaluate(g[e],c,h0)
                total+=t*prod((9*p[i])**k for i,k in zip(l,e))
    res=total-84*data['z'][-1]
    print('contacts',sum(q>0 for q in p),'distinct weights',len(set(p)),'residual',res,flush=True)
    assert res==0
def mutate(data,key,pos):
    r=deepcopy(data)
    r[key][pos]=-200*r['scale']
    try:assert err3(r)>0
    except AssertionError:print('rejected mutation',key,pos,flush=True)
    else:raise AssertionError
if __name__=='__main__':
    data=load(sys.argv[1])
    check_frame(data,frame);check_frame(data,padded)
    for key,pos in [('gram',0),('gram',-1),('z',0)]:mutate(data,key,pos)
