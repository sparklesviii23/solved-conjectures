"""Use native AND and modular powering as semantic test doubles for large registers."""
from math import factorial
def packed(n,rank):
    t=n+1
    D,H=1<<((n+2)**2),1<<t
    B=D*H
    c=n*t if rank else n
    k=c+1
    A=B**k
    E=A**t
    F=factorial(t)
    b,a=B-1,A-1
    U,G=a//b,(E-1)//b
    G1=(A*(c*B-k)+B)//(b*b)
    R=sum((F//j)*A**j for j in range(2,n+1)) # identity (35)
    if n<=2: assert R==(E*E+1-pow(a,E*F,E*E))//E-F*A
    kap=(D+F-1)//F
    def mask(x,y):
        assert 0<=x<E and 0<=y<E
        return x&y
    W=(mask(kap*R*G1,D*(H-1)*G)//D)%a
    delta=(A-B+1)*W%A-(B**t-B**2)//b
    Y=H*U
    P=U-1-B-mask(delta+(H-1)*U,Y)//H
    if not rank: return P%b
    S=P*U%A
    return k-(mask(S+(H-n)*U,Y)//H)%b
primes=[i for i in range(2,100) if all(i%d for d in range(2,i))]
for n in range(1,8):
    assert packed(n,True)==primes[n-1]
    assert packed(n,False)==sum(i<=n for i in primes)
print("sieve and rank 1..7 passed with native mask and reciprocal identity (35)")
def common(E):
    ell=E-1
    m=2**ell
    M=m+m
    X=M**(m+1)
    Y=(X+1)**ell+1
    C,V,K,u=1+X*Y,1+Y,X**m-2,M-1
    return lambda a,b: ((((C**a*V**(ell-a)//Y**b)%Y)**m%K%M)**E%(u*u))//u
for E in (2,4,8):
    mask=common(E)
    for a in range(E):
        for b in range(E):
            assert mask(a,b)==a&b
print("exact shared mask on all arguments below 2,4,8 passed")
