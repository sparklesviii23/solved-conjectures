"""Finite consistency tests for the large-value and endpoint order arguments."""
from check_exact import D
from check_fibers import tables
from check_roots import w
from math import pi
from cmath import exp
from collections import Counter
from itertools import product
from random import Random

rng=Random(26104)


def signed(c,x,y):
    return D(x)-D(y)-c*(x-y)


def check_cuts():
    ntest=0
    for j in range(2,9):
        N=1<<j
        for c in range(0,N,2):
            Z=tables(j,c)[2]
            prev=tables(j-1,c)[2]
            total=sum(Z)-2*sum(prev)
            for b in range(1,j):
                M=1<<b
                v=j-b
                m=1<<v
                outs,a,_=tables(v,c-b)
                a0=tables(v-1,c-b)[1]
                def f(z):
                    co=sum(a[h]*a[(h+z)%m] for h in range(m))
                    co0=sum(a0[h]*a0[(h+z)%(m//2)] for h in range(m//2))
                    return co-2*co0
                low=Counter()
                for x in range(1,M,2):
                    for y in range(0,M,2):
                        val=signed(c,x,y)
                        if val%M==0:
                            low[(val//M)%m]+=2
                assert sum(f(z)*freq for z,freq in low.items())==total
                for z in rng.sample(list(low),min(2,len(low))):
                    spectral=sum(w(v,c-j,h)*exp(2j*pi*h*z/m) for h in range(1,m,2))
                    assert abs(f(z)/m-spectral)<1e-8
                ntest+=1
    print('signed cuts and odd-frequency filters',ntest)


def check_collision():
    count=0
    for L in range(1,8):
        for e in product(range(-2,3),repeat=L):
            if not any(e):continue
            X=sum(d<<p for p,d in enumerate(e))
            Y=sum((p*d)<<p for p,d in enumerate(e))
            b=rng.randrange(10)
            if X==0:
                p=next(p for p,d in enumerate(e) if d)
                assert abs(e[p])==2 and e[p+1]%2
                assert Y%(1<<(p+2))==1<<(p+1)
            else:
                g=X&-X
                assert g<=1<<L
                if Y%g==0:
                    m=1<<(L+5)
                    c=(b+(Y//g)*pow(X//g,-1,m))%m
                    assert (Y+(b-c)*X)%(m*g)==0
                    assert all((Y+(b-c-d)*X)%(m*g) for d in (-1,1))
            count+=1
    print('short block exclusions',count)


def center(x,n):
    return (x+n//2)%n-n//2


def check_cost_lists():
    for _ in range(3000):
        h=rng.randrange(10,110)
        L=rng.randrange(1,h)
        a=rng.randrange(1<<h)
        u=rng.randrange(1<<h)
        Q=1<<h
        x=center(a,Q)
        y=center((u+h)*a,Q)
        A,B=x,y
        t1=t2=0
        for j in range(h,h-L,-1):
            X=center(2*x,Q)
            Y=center(2*y-2*x,Q)
            s=(2*x-X)//Q
            t=(2*y-2*x-Y)//Q
            if max(abs(x),abs(y))*100<=3*Q:assert not s and not t
            t1,t2=2*t1+s,2*t2-2*t1+t
            assert X==center(a<<(h-j+1),Q)
            assert Y==center(((u+j-1)*a)<<(h-j+1),Q)
            x,y=X,Y
        assert A*(1<<L)==x+Q*t1
        assert (B-L*A)*(1<<L)==y+Q*t2
        d=rng.randrange(1,min(L,h-L)+1)
        p=h-L-d
        a1=a^(1<<(p+rng.randrange(d)))
        T=(u+h)%(1<<h)
        X=(a>>p)-(a1>>p)
        Y=((a*T%Q)>>p)-((a1*T%Q)>>p)
        g=X&-X
        assert g<1<<d and Y%g==0
        assert ((Y//g)*pow(X//g,-1,1<<L)-T)%(1<<L)==0
    print('backward torus maps and two-word recovery',_+1)


def check_high_moments():
    for v in range(1,7):
        N=1<<v
        for u in range(min(9,N)):
            weights=[w(v,u,a) if a%2 else 0 for a in range(N)]
            f=[sum(t*exp(2j*pi*a*z/N) for a,t in enumerate(weights)) for z in range(N)]
            assert all(abs(q.imag)<1e-8 for q in f)
            conv=[1]+[0]*(N-1)
            for k in range(1,9):
                conv=[sum(p*conv[(x-a)%N] for a,p in enumerate(weights)) for x in range(N)]
                if k%2==0:
                    assert abs(sum(q.real**k for q in f)-N*conv[0])<1e-6
    print('weighted convolution identities to power',k)


if __name__=='__main__':
    check_cuts()
    check_collision()
    check_cost_lists()
    check_high_moments()
