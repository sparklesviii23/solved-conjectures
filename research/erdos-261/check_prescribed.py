"""Finite tests for prescribed.md and paired.md, using integer arithmetic throughout."""
from math import gcd, lcm

from check_exact import D


def params(v, P, M, g):
    Y = (1 << v)-1
    B = Y//P
    a = Y*B
    assert P*B == Y and v % P == 0 and M % v == 0 and 2*M == v*v*B*g
    assert a.bit_count() == v
    assert D(a) == Y*(D(B)-2)+v*B*(1 << v)
    assert D(a) % Y == 0
    # Compute j modulo v B without forming 2^M. A multiple of v B
    # is also a period of 2 modulo a.
    per = v*B
    j, rem = divmod(2*(pow(2, M, a*per)-1) % (a*per), a)
    assert not rem and j % v == 0 and (j//v-g) % B == 0
    Z = pow(2, j, a)
    assert Z == (1+Y*g) % a and gcd(Z+1, a) == 1
    for ell in (0,1,3,7,128):
        C = (pow(Z, 2*ell, a)-1)*pow(Z+1, -1, a) % a
        assert C == (Y*g*ell) % a
    if gcd(g, B) == 1:
        ell = -D(a)//Y*pow(2*g,-1,B) % B
        C = (pow(Z, 2*ell, a)-1)*pow(Z+1, -1, a) % a
        assert (pow(2, M+1, a)*C+D(a)) % a == 0
    return Y,B,a,Z


def long_params(v, P, factor):
    Y = (1 << v)-1
    B = Y//P
    a = Y*B
    z = ((-D(a)//Y) * pow(2*factor,-1,B)) % B or B
    M = v*v*B*factor*z//2
    Y,B,a,Z = params(v, P, M, factor*z)
    assert (pow(2,M+1,a)*(Z-1)+D(a)) % a == 0
    assert (pow(2,M+1,a)*Z+D(a)-2) % a == 0
    return z


def direct(v,P,M,ell):
    Y=(1<<v)-1
    a=Y*(Y//P)
    j,rem=divmod((2<<M)-2,a)
    assert not rem and 1<<j>a
    Z=1<<j
    d=a*(Z+1)
    s=M+2*j*ell
    assert d.bit_count()==2*v
    C=(Z**(2*ell)-1)//(Z+1)
    assert (2<<s)-2+D(d)==(Z+1)*((2<<M)*C+j*a+D(a))
    H,r=divmod((2<<s)-2+D(d),d)
    if r:return 0
    n,q=H-s,(1<<s)-d
    assert H*q-D(q)==n<<s and n>=2 and 0<q<1<<s and q%2
    assert s-q.bit_count()==2*v-1
    if ell==1:
        q2=(1<<(M+j))-a
        assert H*q2-D(q2)==(n+j)<<(M+j)
        assert H*a==(2<<(M+j))+D(a)-2
    return 1


def suffix(h):
    mod=1<<h
    S={-pow(3**t*7**u,-1,mod)%mod for u in (0,1) for t in range(1,1+(mod>>2))}
    assert S==set(range(1,mod,2))
    for q in S:
        a=(-q)%mod
        H=(D(a)-2)*pow(a,-1,mod)%mod
        assert H==D(q)*pow(q,-1,mod)%mod


def lift_test(Q, a, n0):
    # Use arithmetic on the exponents. Here a is a unit at every
    # prime up to Q. The test only checks the finite congruence lifting.
    L=lcm(*range(1,Q+1))
    M=L+8
    assert gcd(a,L)==1
    F=1
    for p in range(2,Q+1):
        while L%(p*F)==0:
            R=p*F
            def signed(m):
                j=(pow(2,m+1,L)-2)*pow(a,-1,L)%L
                return (pow(2,m+j+1,R)-2+D(a)-a*(m+2*j+n0))%R
            vals=[signed(M+i*F) for i in range(p)]
            assert set(vals)==set(range(0,R,F))
            M+=F*vals.index(0)
            F=R
    assert F==L
    j=(pow(2,M+1,L)-2)*pow(a,-1,L)%L
    assert (pow(2,M+j+1,Q)-2+D(a)-a*(M+2*j+n0))%Q==0


if __name__=="__main__":
    count=0
    for t,u in ((1,0),(2,0),(3,0),(4,0),(1,1),(2,1),(3,1)):
        P=3**t*7**u
        v=2*P
        B=((1<<v)-1)//P
        for z in (1,2,3,5,7,13,35):
            params(v,P,v*P*B*z,z)
            count+=1
        long_params(v,P,1)
    # Smaller admissible values rho=3, r=7, p=127 for the prime construction
    # test its divisibility identities, independently of any requested class.
    v,P=889,127
    B=((1<<v)-1)//P
    params(v,P,3*v*v*B,6)
    long_params(v,P,6)
    for h in range(3,14):
        suffix(h)
    for Q in range(1,49):
        for n0 in range(Q):
            lift_test(Q,53*59,n0)
    # v=2, P=1 is a small instance of the construction in Section 1.
    direct_count=0
    for M in (6,12):
        for ell in range(1,13):
            direct_count+=direct(2,1,M,ell)
    assert direct_count and direct(2,1,12,1)
    print("PASS",count+1,"modular parameter checks, 8 paired constructions,",
          direct_count,"explicit words, all odd suffixes through 13 bits and 1176 residue lifts")
