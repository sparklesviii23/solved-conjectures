"""Exact identity checks using independent normalized columns and cost contractions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from liftcheck import *
from itertools import permutations,combinations
def dot(x,y):return sum(u*v for u,v in zip(x,y))
def frame(k):
    R=[];W=[];V=[];S=[]
    E=[[F(i==j) for j in range(3)] for i in range(3)]
    def rotate(rows,i,j,a,b):
        x,y=rows[i],rows[j]
        rows[i]=[a*u+b*v for u,v in zip(x,y)]
        rows[j]=[-b*u+a*v for u,v in zip(x,y)]
    for j,w in enumerate(([F(17,100),F(1,10),F(19,300)] if k==9 else [F(19,100),F(43,300),F(0)])):
        q=E[:]
        for n in range(j+1):
            rotate(q,n%3,(n+1)%3,F(3,5),F(4,5))
            rotate(q,2,0,F(5,13),F(-12,13))
        for i in range(3):
            R.append(q[i]);W.append(w)
            V.append(q[(i+1)%3]);S.append(F(1)+(len(R)-1)*F(1,4))
    return R,W,V,S
def evaluate(r,c,ops,marks):
    def elem(x,y):return dot(r[x],r[y])
    h=[elem(marks[i],marks[j]) for i,j in [(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]]
    @functools.lru_cache(None)
    def mono(k):
        a=F(1)
        for t in h:a*=t**(k%16);k//=16
        assert k==0
        return a
    def ev(p):return sum(x*mono(k) for k,x in p.items())
    z=F(0)
    for i,W in zip(marks,ops):
        v,s=c[i]
        a=[dot(v,r[j]) for j in marks]
        z+=s*(ev(W.c)+sum(a[i0]*a[j0]*ev(p) for (i0,j0),p in W.B.items()))
    return z
def test(k,d,h):
    r,w,v,s=frame(k);c=list(zip(v,s))
    assert sum(w)==1 and all(dot(a,b)==0 for a,b in zip(r,v))
    assert all(sum(w[t]*r[t][i]*r[t][j] for t in range(9))==F(i==j,3) for i in range(3) for j in range(3))
    a=w[0];M=dot(w,s)-a
    z=[(i*i*37+83*i+81)%169-84 for i in range(len(allcols(a,M,d,h,2,True)[0]))]
    A0,W=operators2(a,M,d,h,z,2,True)
    ordinary=sum(w[i]*w[j]*w[l]*evaluate(r,c,A0[1],(i,j,l)) for i,j,l in combinations(range(1,9),3))
    total=0
    for i,j in combinations(range(1,9),2):
        u=9*w[i];y=9*w[j]
        for (f,g),T in W.items():
            total+=u**f*y**g*evaluate(r,c,T[1],(i,j,0))
            if f!=g:total+=u**g*y**f*evaluate(r,c,T[1],(j,i,0))
    diff=total+81*ordinary-63*M*z[-1]
    print(k,'rays',d,h,'residual',diff,flush=True)
    assert diff==0
if __name__=='__main__':
    test(9,2,1);test(6,2,2)
    if len(sys.argv)>1:
        from copy import deepcopy
        data=load(sys.argv[1])
        for key,pos in [('gram',0),('gram',-1),('z',0)]:
            obj=deepcopy(data)
            obj[key][pos]=-100*obj['scale']
            try:check2(obj)
            except AssertionError:print('rejected mutation',key,pos,flush=True)
            else:raise AssertionError
