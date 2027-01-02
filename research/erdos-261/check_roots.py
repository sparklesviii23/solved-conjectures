"""Finite tests of the endpoint moment and of the dilation estimate inputs."""
import cmath
from math import cos, pi
from random import Random
from itertools import product
from collections import Counter
from fractions import Fraction
from check_exact import D
from check_fibers import tables

rng = Random(26103)


def w(v,u,a):
    return prod(cos(pi*((u+j)*a%(1<<j))/(1<<j))**2 for j in range(1,v+1))


def prod(xs):
    p=1
    for x in xs:
        p*=x
    return p


def check_mixtures():
    count=0
    for r in range(1,7):
        N=1<<r
        for lam in range(1,min(11,N),2):
            for mask in range(min(N,8)):
                tot=0
                for u in range(N):
                    val=0
                    for a in range(N):
                        val+=prod(cos(pi*((u+j)*(lam if mask>>(j-1)&1 else 1)*a%(1<<j))/(1<<j))**2
                                  for j in range(1,r+1))
                    tot+=val
                assert abs(tot/N-1-r/2)<1e-8
                count+=1
    for _ in range(300):
        r=rng.randint(1,6)
        h=rng.randint(1,8)
        m=rng.randrange(1<<h)
        lam=2*rng.randrange(80)+1
        u=rng.randrange(300)
        def block(a0):
            return sum(prod(sum(cos(pi*((u+j)*l*(a0+(b<<h))%(1<<j))/(1<<j))**2
                                for l in (1,lam))*.5
                            for j in range(h+1,h+r+1)) for b in range(1<<r))
        assert block(m)<=block(0)+1e-8
    print('mixture means', count, 'translated blocks',300)


def check_markov():
    # Weight is the joint probability of the pair (a,u a).
    law={(1,1):1.}
    assert w(1,1,1)==1
    for j in range(1,9):
        N=1<<j
        next_law={}
        for (a,b),p in law.items():
            A=a/N
            B=(b+j*a)%N/N
            for e,f in product((0,1), repeat=2):
                ap=a+e*N
                bp=((b+j*a)%N+a+f*N-(j+1)*ap)%(2*N)
                pp=.5*p*cos(pi*(A+B+f)/2)**2
                assert (ap,bp) not in next_law
                next_law[ap,bp]=pp
                up=bp*pow(ap,-1,2*N)%(2*N)
                assert abs(w(j+1,up,ap)/N-pp)<1e-10
        assert abs(sum(next_law.values())-1)<1e-9
        # The omitted lifts of u=0 mod 2 have weight zero.
        law=next_law
    for h in range(1,8):
        A=rng.random()
        B=rng.random()
        for m,n in product(range(-6,7),repeat=2):
            def e(x):
                return cmath.exp(2j*pi*x)
            left=sum(.5*cos(pi*(B+A+f)/2)**2*e((m*(A+ep)+n*(B+A+f))/2)
                     for ep,f in product((0,1),repeat=2))
            right=0 if m%2 else .5*sum(e((m//2+l)*A+l*B) for l in (n//2,(n+1)//2))
            assert abs(left-right)<1e-9
    print('weighted Markov laws to depth',j+1,'and',h*169,'character identities')


def h(x,m):
    return D(x)*pow(x,-1,m)%m


def check_roots():
    C={}
    bs={}
    Hs={}
    for t in range(1,11):
        n=1<<t
        roots=[[] for _ in range(n)]
        for x in range(1,n,2):
            roots[h(x,n)].append(x)
        bs[t]=list(map(len,roots))
        Hs[t]=[Fraction(sum(tables(t,c)[2]),n) for c in range(n)]
        assert sum(bs[t])==n//2
        if t>=2:
            assert all(bs[t][u]+bs[t][u+n//2]==2*bs[t-1][u] for u in range(n//2))
        A=Counter()
        for group in roots:
            for x,y in product(group,repeat=2):
                if x!=y:
                    diff=x^y
                    A[(diff&-diff).bit_length()-1]+=1
        assert A[1]==0
        assert sum(A.values())+n//2==sum(a*a for a in bs[t])
        for i in range(1,t):
            C[t,i]=Fraction(A[i],n)
            j=t-i
            N=1<<i
            M=1<<j
            Z=[tables(j,u)[2] for u in range(M)]
            count=sum(Z[(h(z+(X<<i),n)-i)%M][X] for z in range(1,N,2) for X in range(M))
            assert count==A[i]
            if j<=i:
                assert C[t,i]==sum(bs[i][c]*Hs[j][(c-i)%M] for c in range(N))/N
        if t<6:continue
        b=(t+1)//2
        v=t-b
        m=1<<v
        diff=Counter()
        for c0 in range(1<<b):
            group=[x for x in range(1,1<<b,2) if h(x,1<<b)==c0]
            if len(group)<2:continue
            u=c0-b
            f=tables(v,u)[1]
            f0=tables(v-1,u)[1]
            p={x:(D(x)-x*c0)>>b for x in group}
            for x,y in product(group,repeat=2):
                if x==y:continue
                i=((x^y)&-(x^y)).bit_length()-1
                val=0
                for w0 in range(m):
                    a=(w0*x-p[x])%m
                    d=(w0*y-p[y])%m
                    val+=f[a]*f[d]-f0[a%(m//2)]*f0[d%(m//2)]
                diff[i]+=val
                lam=pow(x,-1,m)*y%m
                bound=sum((w(v,u-v,k)*w(v,u-v,lam*k))**.5 for k in range(1,m,2))
                assert abs(val)/m<=bound+1e-8
        for i in range(1,b):
            assert Fraction(diff[i],n)==C[t,i]-C[t-1,i]
    print('root moments, pairs and Fourier lifts through depth',t)


def check_bit_constraints():
    count=0
    for _ in range(20000):
        r=rng.randint(5,55)
        k=rng.randrange(5,80)
        j=rng.randint(k+r-2,k+r-1)
        hgap=rng.randint(1,k+r-j)
        Z=(rng.randint(-1000,1000)<<j)+rng.randint(-(1<<max(0,k-8)),1<<max(0,k-8))
        if abs((hgap*Z+(1<<(j-1)))%(1<<j)-(1<<(j-1)))*(1<<(r+6))>5*(1<<j):continue
        assert (Z>>k)% (1<<(r-3)) in (0,(1<<(r-3))-1)
        count+=1
    print('phase to digit constraints',count)


if __name__=='__main__':
    check_mixtures()
    check_markov()
    check_roots()
    check_bit_constraints()
