"""Exact checks for dec14-caterpillar-scale.md. Python 3.10+, no dependencies."""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import prod,comb

def data(w,H,q,J):
    M=len(w)-1
    X=[q**c for c in range(4)]
    W=[sum(X)-x for x in X]
    C=D=F(0);L=[F(0)]*len(w)
    Z=sum(x*t for x,t in zip(X,W))
    for a in product(J,repeat=M+1):
        if any(i==j for i,j in zip(a,a[1:])):continue
        s=prod(X[c]*W[c]**(-1+(i==0)+(i==M)) for i,c in enumerate(a))
        for i,c in enumerate(a):L[i]+=s*(1 if c==0 else 0)
        s*=prod(H[c]**t for c,t in zip(a,w));C+=s
        u=X[a[0]]*W[a[0]]*H[a[0]]**w[0]
        for i in range(M):u*=X[a[i+1]]*H[a[i+1]]**w[i+1]/W[a[i]]
        D+=u
    assert C==D
    if len(J)==4 and all(h==1 for h in H):assert C==Z
    assert L==L[::-1]
    return L,C

def Fdirect(b,q):
    X=[q**c for c in range(4)]
    W=[sum(X)-x for x in X];g=[1]*4
    for i,k in enumerate(b):
        F1=[X[c]*W[c]**(k-1+(i==0)+(i==len(b)-1))*g[c]for c in range(4)]
        g=[sum(F1)-v for v in F1]
    return sum(F1)

def fullrank(V,p=1_000_003):
    r=0
    for j in range(len(V[0])):
        k=next((i for i in range(r,len(V))if V[i][j]),None)
        if k is None:return False
        V[r],V[k]=V[k],V[r]
        for i in range(r+1,len(V)):
            t=V[i][j]*pow(V[r][j],-1,p)%p
            V[i]=[(a-t*b)%p for a,b in zip(V[i],V[r])]
        r+=1
    return True
def ranks():
    p=1_000_003
    for m in range(2,51):
        rows=[];k=(m+1)//2
        for q in range(2,2*k+6):
            X=[pow(q,c,p)for c in range(4)]
            W=[sum(X)-t for t in X]
            V=[[1]*3]
            for i in range(m-1):
                A=[x*t%p for x,t in zip(X,V[-1])]
                V.append([(sum(A)-a)*pow(t,-1,p)%p for a,t in zip(A,W)])
            for c in range(3):
                rows.append([V[i][c]*V[m-1-i][c]%p for i in range(k)])
        assert fullrank(rows)
    print("full reflected first-moment ranks 2..50")
def check():
    r=Random(503)
    for m in range(2,8):
        for q in (F(1,2),F(3,5)):
            w=[r.randrange(1,5) for _ in range(m)]
            X=[q**c for c in range(4)]
            W=[sum(X)-x for x in X]
            data(w,[1]*4,q,range(4))
            K=r.randrange(1,6)
            _,s=data(w,[v**K for v in W],q,range(4))
            assert s==Fdirect([K*t for t in w],q)
            L,_=data(w,[1]*4,q,range(3))
            V=[[1]*3]
            for i in range(m-1):
                A=[x*t for x,t in zip(X,V[-1])]
                V.append([(sum(A)-a)/t for a,t in zip(A,W)])
            assert L==[X[0]*W[0]*V[i][0]*V[m-1-i][0]for i in range(m)]
    print("full/restricted path transfer and weighted aliases")
if __name__=="__main__":
    check(); ranks()
