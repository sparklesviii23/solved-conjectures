from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ring import *
from math import comb
from itertools import combinations_with_replacement
from functools import lru_cache
import envelope as E
# Real and complex representations. Node arrays use row-major real diagonals,
# real lower triangle, imaginary upper triangle interpreted as the conjugate's sign below.
pairs=O.pairs
N=sum(k*k for k in O.dims)
unit=10**9
margin=10000
def chart(p):
    # sign of real part, optional real slice.
    return p
def elements():
    off=0
    for A,n in zip(tests(),O.dims,strict=True):
        assert len(A)==n*n
        for a in range(n):
            for b in range(a+1):
                M=A[n*a+b]
                assert M.a==cc(A[n*b+a]).a
                for (i,p,q),c in M.a.items():
                    assert i==0 or a>b
                    k=off+(n*b+a if i else n*a+b)
                    yield p,q,k,c*(1+(a!=b))
        off+=n*n
    assert off==N
@lru_cache(maxsize=1)
def tensors(delta=0):
    # Unscaled quadratic forms (off-diagonal coefficient equals 2 Mij).
    G=list(elements())
    S=score()-delta*X[2]*X[6]*(r+r**2).real()
    assert all(not i for (i,p,q)in S.a)
    T=[(p,q,-1,c)for (i,p,q),c in S.a.items()]
    T.extend(((i,i),null[2],-1,-F(1,margin))for i in range(19))
    return T,G
def terms(sign,active,delta=0):
    # Each inactive coordinate is a fixed rational pair (major,minor).
    T,G=tensors(delta)
    L={}
    for p,q,k,v in T+G:
        c=-v if k>=0 else v
        if sign==-1 and q[6]%2:c=-c
        inds=[]
        for j,t in enumerate(active):
            a,b=q[2*j:2*j+2]
            if t is None:inds.append((a,b))
            else:c*=t[0]**a*t[1]**b
        if not c:continue
        d=L.setdefault((pairs.index(p),tuple(inds)),{})
        d[k]=d.get(k,0)+c
    A=tuple((idx,g,tuple((k,v)for k,v in row.items()if v))for (idx,g),row in L.items() if any(row.values()))
    return A
@lru_cache(maxsize=64)
def design(sign,active,delta=0):
    t=terms(sign,active,delta)
    den=lcm(*(F(v).denominator*(unit if k>=0 else 1)for i,g,row in t for k,v in row))
    L=[]
    for i,g,row in t:
        r=[]
        for k,v in row:
            a=v*den/(unit if k>=0 else 1)if isinstance(v,F)else F(v*den,unit if k>=0 else 1)
            assert a.denominator==1
            r.append((k,a.numerator*(1+(pairs[i][0]==pairs[i][1]))))
        L.append((i,g,tuple(r)))
    return tuple(L),den
def bind(sign,active,z,delta=0):
    assert len(z)==N
    t,den=design(sign,active,delta)
    a=[[]for p in pairs]
    for i,g,row in t:
        a[i].append((g,sum(v*(z[k]if k>=0 else 1)for k,v in row)))
    return a,den
def check(z,real=False):
    assert len(z)==N and all(type(q)==int for q in z)
    w=0
    for n in O.dims:
        A=[[z[w+max(i,j)*n+min(i,j)]for j in range(n)]for i in range(n)]
        B=[[((i>j)-(i<j))*z[w+min(i,j)*n+max(i,j)]for j in range(n)]for i in range(n)]
        if real:
            assert all(x==0 for y in B for x in y)
            assert E.positive(A)
        else:
            assert E.positive([a+[-x for x in b] for a,b in zip(A,B)]+[b+a for a,b in zip(A,B)])
        w+=n*n
def trig(t,k):
    s=2*t/(1+t*t);c=(1-t*t)/(1+t*t)
    return (s,c)if k<2 else (c,s)
def pointval(sign,active,pt,z,delta=0):
    T,den=bind(sign,active,z,delta)
    a=[trig(t,k)for k,t in zip((j for j in range(4)if active[j] is None),pt)]
    def val(g):
        v=1
        for (c,d),(f,h)in zip(a,g):v*=c**f*d**h
        return v
    w={g:val(g)for r in T for g,b in r}
    return [F(sum(c*w[g]for g,c in r))/(2*den)for r in T]
if __name__=="__main__":
    for q in [(None,)*4,(None,None,None,(1,0)),(None,None,(1,0),(1,0))]:
        G,D=design(1,q)
        print("active",q,"rows",len(G),"terms",sum(len(t)for i,g,t in G),"den",D)
