"""Finite tests of the congruence and product identities in local_exact.md."""
from math import gcd,lcm
from check_multicarries import D


def build(v0,W,e):
    P,rem=divmod((1<<v0)-1,W)
    assert not rem and P>e
    v=v0*P
    Z=1<<v
    Y=Z-1
    B,r=divmod(Y,P)
    assert not r
    d=e*Y*B
    assert D(d)==Y*(D(e*B)-2)+v*e*B*Z
    assert d.bit_count()==v
    assert (-d-e*W)%(1<<v0)==0
    if e==3:assert D(3*B)%3==D(3*W)%3
    k0=-(D(e*B)-2+e*v0*Z)*pow(2,-1,B)%B
    return P,v,B,d,k0


def verify_class(v0,W,e,F,epsilon):
    P,v,B,d,k0=build(v0,W,e)
    assert gcd(v*B,F)==1
    if e==3:
        assert W%3==(-1)**(epsilon+1)%3
        assert D(3*W)%3==(2-2*epsilon)%3
    Dd=D(d)
    image=set()
    # Powers need only be computed modulo e F, since d/e is a unit.
    for s0 in range(epsilon,F,2):
        k=k0+B*((s0*pow(v,-1,F)-k0)*pow(B,-1,F)%F)
        assert k>0 and (k-k0)%B==0 and (v*k-s0)%F==0
        assert k%2==epsilon
        s=v*k
        top=pow(2,s+1,e*F)-2+Dd
        assert top%e==0
        n=(top//e*pow(d//e,-1,F)-s)%F
        assert n%2==epsilon
        image.add(n)
    assert image==set(range(epsilon,F,2))
    return len(image)


def short_examples():
    # Test the general template with small odd v0, and direct finite words.
    count=0
    for v0,W,e in ((3,1,1),(3,1,3),(5,1,1),(5,1,3)):
        P,v,B,d,k0=build(v0,W,e)
        Z=1<<v
        for k in range(1,11):
            s=v*k
            R=(pow(Z,k)-1)//(Z-1)
            assert (2<<s)-2+D(d)==(Z-1)*(2*R+D(e*B)-2+e*v0*Z)
            assert ((2*R+D(e*B)-2+e*v0*Z)%B==0)==(k%B==k0)
            count+=1
    return count


def choose_W():
    # p=23 is 7 mod 16 and -1 mod 3. Small w is chosen for every h.
    p=23
    total=0
    for h in range(3,10):
        w=next(j for j in range((1<<h)-1,200000,1<<h)
               if j%3==2 and all(j%d for d in range(2,int(j**0.5)+1)))
        seen=set()
        for e in (1,3):
            for eps in (0,1):
                for t in range(1,(1<<(h-3))+1):
                    xi=int(e==3 and pow(p,t,3)!=(-1)**(eps+1)%3)
                    X=p**t*w**xi
                    D0=D(e*X)
                    for sign in (-1,1):
                        l=next(i for i in range(6) if (-1)**i==sign and
                               (e==1 or (D0-2*i-2+2*eps)%3==0))
                        # Check each update exactly for moderately sized W.
                        Y=X
                        for _ in range(l):
                            a=max(h,(e*Y).bit_length()+1)|1
                            Y*=(1<<a)-1
                        assert Y%(1<<h)==sign*X%(1<<h)
                        if e==3:
                            assert Y%3==(-1)**(eps+1)%3
                            assert (D(3*Y)-2+2*eps)%3==0
                        seen.add((eps,(e*Y)%(1<<h)))
        assert len(seen)==1<<h
        total+=len(seen)
    return total


if __name__=="__main__":
    num=short_examples()
    hits=choose_W()
    p=verify_class(11,23,3,2**5*3**4,0)
    p+=verify_class(25,18631,3,2**5*3**4,1)
    p+=verify_class(11,23,1,lcm(*range(1,10)),0)
    p+=verify_class(11,23,1,lcm(*range(1,10)),1)
    print("PASS",num,"product identities,",hits,"parity and terminal patterns,",
          p,"distinct starting classes across four tests")
