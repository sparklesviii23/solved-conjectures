"""Integer certificate and direct polynomial replay for the reversal note.
CPython 3.10+, assertions enabled, no external dependencies.
"""
from fractions import Fraction as F
from random import Random
from math import factorial

def vp(x,p):
    if not x:return 100000
    a,b=F(x).as_integer_ratio()
    v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v

def coords(a,p):
    w=[]
    z=F(0)
    for i in reversed(a):
        z=(i-z)/p
        w.append(z)
    return w[::-1]

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def product(p,q):
    return [sum(p[j]*q[i-j]for j in range(i+1))for i in range(5)]

def extract(P,Q,n,J):
    p=len(J)-1
    S=[0]*5
    j=0
    while P:
        P,a=P>>(Q.bit_length()-1),P&(Q-1)
        for i in range(5):
            S[i]+=a*(p*((p+1)*j-sum(J)*n))**i
        j+=1
    return [F(s,(p+1)**i*factorial(i))for i,s in enumerate(S)]

def exterior(a,J,Q):
    p=len(J)-1
    X=[Q**j for j in J]
    W=[sum(X)-x for x in X]
    g=[1]*len(J)
    for i,b in enumerate(reversed(a)):
        h=[x*y**(b-(i>0))*z for x,y,z in zip(X,W,g)]
        g=[sum(h)-x for x in h]
    n=1+sum(a)
    return [[x/((p+1)*p**(n-1))for x in extract(hc,Q,n,J)]for hc in h],h

def evaluate(a,b,L,J):
    m=len(a)
    d=len(L)-1
    p=len(J)-1
    t=F(-1,p)
    n=sum(a)+sum(b)+len(L)+sum(L)
    Q=1<<(2*n+3)
    X=[Q**j for j in J]
    W=[sum(X)-x for x in X]
    C=[v-F(sum(J),p+1)for v in J]
    sigma=dot(C,C)/(p+1)
    u,U=exterior(a,J,Q)
    v,V=exterior(b,J,Q)
    x=coords(a,p);y=coords(b,p)
    assert x[0]==y[0]
    beta=-sum((z-w)*t**i for i,(z,w)in enumerate(zip(L,L[::-1])))/(p+1)
    assert vp(beta,p)==-d
    # Direct polynomial with two fixed endpoint colors; omit their own weights.
    mm=[]
    for j in range(p+1):
        row=[int(i==j)*W[i]**L[0]for i in range(p+1)]
        for k,e in enumerate(L[1:],1):
            G=sum(row)
            row=[(G-r)*w**e*(x if k<d else 1)for r,w,x in zip(row,W,X)]
        mm.append(row)
    N=sum(L)+d-1
    M=[[[x/p**(N+1) for x in extract(r,Q,N,J)]for r in row]for row in mm]
    K=[[[x-y for x,y in zip(M[i][j],M[j][i])] for j in range(p+1)]for i in range(p+1)]
    assert all(K[i][j][1]==beta*(C[i]-C[j])for i in range(p+1)for j in range(p+1))
    # Direct full polynomials in the two orientations (no signed packed subtraction).
    def packed(reverse):
        return sum(U[i]*V[j]*(mm[j][i]if reverse else mm[i][j])
                   for i in range(p+1) for j in range(p+1))
    e=[(r-s)/((p+1)**2*p**(n-1)) for r,s in zip(
        extract(packed(False),Q,n,J),extract(packed(True),Q,n,J))]
    assert e[:3]==[0,0,0]
    a2=sum(row[2] for row in u)
    expected=F(p*p,2)*sigma*((1-x[0])**2+(1-t*t)*(1+sum(a)-m+sum((1-j)**2 for j in x[1:])))
    assert a2==expected
    df2=sum(R[2]-S[2]for R,S in zip(u,v))
    dl=lambda k:dot(C,[R[k]-S[k]for R,S in zip(u,v)])
    lam=p*sigma*(1-x[0])
    assert e[3]==beta*dl(2)
    tail=sum((u[i][2]-v[i][2])*K[i][j][2]for i in range(p+1)for j in range(p+1))/(p+1)
    assert e[4]==beta*(dl(3)-lam*df2)+tail
    if p==2:
        assert vp(e[3],2)>=3-m-d
        if J==(0,1,2):
            assert vp(tail,2)>=2-m-d and vp(beta*dl(3),2)>=2-m-d
    else:
        assert vp(tail,3)>=1-m-d and vp(beta*dl(3),3)>=1-m-d
    return e

def st(w):
    m=len(w)
    def apply(v):
        a=[0,0]+list(v)
        return [6*a[i]+5*a[i-1]+a[i-2]for i in range(2,m+2)]
    return apply(apply(w)[::-1])[::-1]

def test(a,b,L):
    E=[evaluate(a,b,L,J) for J in ((0,1,2),(0,1,3),(0,2,3),(1,2,3))]
    assert E[0][3]==E[3][3]==0 and E[1][3]==-E[2][3]
    assert E[0][4]==E[3][4] and E[1][4]==E[2][4]
    assert 49*E[0][4]==9*E[1][4]
    n=sum(a)+sum(b)+len(L)+sum(L)
    z=sum(e[4]+2*n*h*e[3] for e,h in zip(E,[1,F(4,3),F(5,3),2]))
    assert z==F(116,9)*(E[0][4]-F(3*n,58)*E[1][3])
    return evaluate(a,b,L,(0,1,2,3))

def certificate():
    
    Q=[(0,0,0,0)]
    seen=set(Q)
    for a,b,c,d in Q:
        assert not (any((a,b,c,d)) and (2*d+c)%3==0
                    and abs(6*a+35*b+61*c+30*d)<=24 and abs(6*b+30*c+36*d)<=24)
        for e in range(-5,6):
            v=(b,c,d,e)
            if abs(6*a+35*b+62*c+35*d+6*e)<=24 and v not in seen:
                seen.add(v)
                Q.append(v)
    assert len(Q)==197
    
    print("bounded states",len(Q))

if __name__=='__main__':
    certificate()
    rng=Random(31785)
    for _ in range(70):
        l=[0,0]+[rng.randint(-1,1)for _ in range(rng.randint(1,2))]
        l[-1]=1
        d=st(l+[0,0])
        # Occasionally violate the reverse conditions, preserving only the two forward values.
        if rng.randrange(2):
            d=[0]*(len(d)-3)+[1,5,6]
        a=[max(1,1-x)for x in d]
        b=[x+y for x,y in zip(a,d)]
        L=[rng.choice([1,5])]+[rng.randrange(4)for _ in range(rng.randrange(4))]+[0]
        test(a,b,L)
    print("independent moment and transfer checks",70*5)
    delta=st((0,0,-1,2,-2,1,0,0))
    assert max(map(abs,delta))==25
    for p in (2,3):
        k=coords(delta,p)
        assert k[0]==0
        assert vp(sum(x*(-p)**i for i,x in enumerate(k)),p)>=len(k)-(p==2)
    a=[max(1,1-x)for x in delta]
    b=[x+y for x,y in zip(a,delta)]
    assert test(a,b,[1,0])[4]
    print("arithmetic-only witness",delta)
