"""Exact checks for dec14-caterpillar-binary.md. Python 3.10+, no dependencies."""
from itertools import product
from collections import defaultdict
from math import comb

def poly(B,J):
    m=len(B); n=sum(B)+2
    q=1<<(2*n+3)                # > 4^n; Kronecker substitution
    x=[q**c for c in J]; S=sum(x); h=[1]*len(x)
    for i,b in enumerate(B):
        e=b-1+(i==0)+(i==m-1)
        w=[u*(S-u)**e*v for u,v in zip(x,h)]
        y=sum(w); h=[y-v for v in w]
    out=[]
    while y:
        y,w=divmod(y,q)
        out.append(w)
    return out

def coefficients(B):
    m=len(B)
    return tuple(sum(B[i]*B[m-1-k+i] for i in range(k+1)) for k in range(m-1))
def distances(B):
    n=sum(B)+2; m=len(B)
    return [0,n-1,sum(b*(b+1)//2 for b in B)]+list(reversed(coefficients(B)))

def verify2(B):
    n=sum(B)+2
    for s in (3,4):
        J=range(s)
        P=poly(B,J)
        # Four times second centered exponent moment.
        W=sum((2*i-(s-1)*n)**2*v for i,v in enumerate(P))
        Z=sum(P)
        D=distances(B)
        r=s-1
        a=n*r**(len(D)-1)+2*sum(x*(-1)**j*r**(len(D)-1-j)for j,x in enumerate(D))
        assert W*3*r**(len(D)-1)==Z*(s*s-1)*a,(B,s)

def raw(B,p):
    return sum(x*(-p)**i for i,x in enumerate(coefficients(B)))
def step(B):
    a=sum(B),raw(B,2),raw(B,3)
    return a

def admissible(a,b):
    return a%3 and b%3 and (b-a)%6==3
def compareAB(a,b,m):
    D={}
    for V in product((a,b),repeat=m):
        if V>V[::-1]:continue
        K=step(V)
        if K in D:
            assert (a,b)==(1,2) and D[K][0]==D[K][-1]==V[0]==V[-1]==1
        D[K]=V
def contact(B):
    # All spine endpoints b=1. Defect-spacings list includes endpoints.
    J=[i for i,b in enumerate(B) if i in (0,len(B)-1) or b==2]
    x=[int(b==a+1)for a,b in zip(J,J[1:])]
    return tuple(t+u for t,u in zip(x,x[::-1]))

def H9(B):
    L=sum(B)-len(B)+2; M=3**(L+2)
    P=poly(B,range(4))
    Y=[]
    for p in P[::-1]:
        Y=[(p+(Y[0] if Y else 0))%M]+[(a+3*b)%M for a,b in zip(Y[1:]+[0],Y)]
    assert all(y%3**L==0 for y in Y)
    while Y and not Y[-1]: Y.pop()
    return tuple(y//3**L for y in Y)
def checks(L):
    nv=0; nc=0
    for m in range(2,L+1):
        X={};Y={}
        for w in product((1,2),repeat=m-2):
            B=(1,)+w+(1,)
            sig=sum(B),H9(B)
            Z=sum(B),contact(B)
            assert sig not in X or X[sig]==Z
            assert Z not in Y or Y[Z]==sig
            X[sig]=Z;Y[Z]=sig
            nc+=1
        for w in product((1,2),repeat=m):
            if m<=9:
                verify2(w)
                nv+=1
    print("checked moments",nv,"contact equivalences",nc)

if __name__=="__main__":
    checks(13)
    for a,b in [(1,2),(1,4),(2,5),(4,7),(5,8),(5,14),(8,17)]:
        for m in range(2,15):
            compareAB(a,b,m)
        print('alphabet',a,b,'passed to 14')
    U=(1,1,2,2,2,2,1,1,2,1)
    V=(1,1,1,2,2,1,2,2,2,1)
    assert U!=V and U!=V[::-1] and distances(U)==distances(V)
    assert contact(U)!=contact(V) and H9(U)!=H9(V)
    print("homometric witness",distances(U),contact(U),contact(V))

    X=tuple(map(int,"11222111121"))
    Y=tuple(map(int,"11121112221"))
    assert X!=Y and X!=Y[::-1] and distances(X)==distances(Y)
    assert contact(X)==contact(Y)==(1,1,2,1,1)
    assert H9(X)==H9(Y) and poly(X,range(4))!=poly(Y,range(4))
