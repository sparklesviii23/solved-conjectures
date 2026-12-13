"""Rational degree-five controls for a short arc. Only the score needs enclosures."""
from fractions import Fraction as Z
from math import comb
from functools import lru_cache
def plus(P,Q):
    return [a+b for a,b in zip(P+[0]*max(0,len(Q)-len(P)),Q+[0]*max(0,len(P)-len(Q)))]
def times(P,Q):
    R=[0]*(len(P)+len(Q)-1)
    for i,a in enumerate(P):
        for j,b in enumerate(Q):R[i+j]+=a*b
    return R
def prod(*args):
    v=[1]
    for q in args:v=times(v,q)
    return v
def power(T,d):
    return prod(*([T]*d))
def bern(T,n):
    assert len(T)<=n+1
    return [sum(Z(x*comb(k,j),comb(n,j))for j,x in enumerate(T[:k+1])) for k in range(n+1)]
def mon(B):
    n=len(B)-1
    return [comb(n,j)*sum((-1)**(j-k)*comb(j,k)*B[k]for k in range(j+1))for j in range(n+1)]
def herm(P,R):
    # degree-five Bernstein controls matching values through second derivatives at both ends
    n=max(len(P)-1,len(R)+4)
    B=bern(P,n);s=len(R)-1;H=bern(R,s)
    assert n==s+5
    def left(b,h):
        q=[]
        for i in range(3):
            y=b[i]*comb(n,i)-sum(q[k]*comb(5,k)*comb(s,i-k)*h[i-k]for k in range(i)if i-k<=s)
            q.append(y/(comb(5,i)*h[0]))
        return q
    v=left(B,H)+left(B[::-1],H[::-1])[::-1]
    T=bern(times(mon(v),R),n)
    U=bern(times(mon([0,0,1,1,0,0]),R),n)
    for b,a,e in zip(B,T,U):assert e>0 or(e==0 and a==b)
    err=max(abs(b-a)/e for b,a,e in zip(B,T,U)if e>0)
    return v,[0,0,err,err,0,0]
@lru_cache(None)
def curves(x,y,swap,g):
    assert isinstance(x,Z)and isinstance(y,Z)and 0<=x<y<=1
    V=[x,y-x]
    B=times(V,V)
    R=plus([1],B)
    S=times([2],V);C=plus([1],times([-1],B))
    if swap:S,C=C,S
    D=bern(power(R,2),5)
    assert min(D)>0
    a,b=g
    d=a+b
    P=times(power(S,a),power(C,b))
    if d<=2:
        P=times(P,power(R,2-d))
        V0=bern(times(P,[1,-1]),5)
        V1=bern(times(P,[0,1]),5)
        return tuple((u/z,v/z,0)for u,v,z in zip(V0,V1,D))
    v,e=herm(P,power(R,d-2))
    return tuple((u/z,0,w/z)for u,w,z in zip(v,e,D))
if __name__=="__main__":
    for i in range(9):
        L=curves(Z(1,4),Z(5,16),False,(i,0))
        print(i,[round(float(a+b),6)for a,b,c in L],max(float(c)for a,b,c in L))
