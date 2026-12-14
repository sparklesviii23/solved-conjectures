"""Supplemental exact checks for dec14-caterpillar-uniform.md. Python 3.10+."""
from itertools import permutations, product
from math import comb
from random import Random

def det(A):
    if not A:return 1
    return sum((-1)**i*a*det([r[:i]+r[i+1:] for r in A[1:]]) for i,a in enumerate(A[0]))
def checks():
    assert 4*19**3+8*19**4<1_100_000
    assert 2*(722+2*1_100_000)<4_500_000
    assert 4_500_000*9<4*(4000-4)**2
    assert 4*100+2<100**2//4
    for m in range(2,500):
        assert comb(m+3,3)>=5*m
    triples=list(permutations((-3,-1,1,3),3))
    A=[[a*a,b*b,c*c,a*b,a*c,b*c] for a,b,c in [triples[j] for j in (0,1,2,3,4,6)]]
    assert det(A)==-184320

def mat_mul(X,Y):
    return [[sum(u*v for u,v in zip(row,col)) for col in zip(*Y)] for row in X]
def moments(m,h,f):
    # Left-to-right unnormalized path products. No square roots.
    A=[[t*(i!=j)for j,t in enumerate(h)]for i in range(4)]
    F=[[f[i]*(i==j) for j in range(4)] for i in range(4)]
    V=[[int(i==j)for j in range(4)]for i in range(4)]
    P=[V]; W=[mat_mul(V,F)]
    for _ in range(1,m):
        P.append(mat_mul(P[-1],A)); W.append(mat_mul(P[-1],F))
    l=[mat_mul([h],W[i]) for i in range(m)]
    L=[sum(mat_mul(l[i],P[m-1-i])[0]) for i in range(m)]
    B=[[0]*m for _ in range(m)]
    for i in range(m):
        for j in range(i,m):
            B[i][j]=B[j][i]=sum(mat_mul(mat_mul(l[i],W[j-i]),P[m-1-j])[0])
    return L,B

def direct(m,h,f):
    L=[0]*m; B=[[0]*m for _ in range(m)]
    for w in product(range(4),repeat=m):
        if any(a==b for a,b in zip(w,w[1:])):continue
        t=1
        for a in w:t*=h[a]
        for i,a in enumerate(w):
            L[i]+=t*f[a]
            for j,b in enumerate(w):B[i][j]+=t*f[a]*f[b]
    return L,B

P=1_000_003
def include(basis,row):
    row=[x%P for x in row]
    for i,x in enumerate(row):
        if x:
            if i in basis:
                for j,y in enumerate(basis[i],i):row[j]=(row[j]-x*y)%P
            else:
                t=pow(x,-1,P)
                basis[i]=[(y*t)%P for y in row[i:]]
                return

def ranks():
    r=Random(501)
    for m in range(2,17):
        M=m-1; k=m//2
        S=(m+1)//2; T=k*(k+1)//2
        A={}; D={}
        for step in range(2*T+10):
            h=r.sample(range(1,40),4); f=r.sample(range(-7,7),4)
            a,b=moments(m,h,f)
            if m<=6 and step==0:assert (a,b)==direct(m,h,f)
            include(A,[a[i] for i in range(S)])
            include(D,[b[i][j]-b[i][M-j] for i in range(k) for j in range(i,k)])
            if len(A)==S and len(D)==T:break
        assert len(A)==S and len(D)==T
    print("path marked-moment full ranks, orders 2..16")

def fourpole():
    # Direct spectral expansion and the R_a R_b coefficient identity.
    r=Random(502)
    for M in range(1,21):
        for _ in range(15):
            a,b,c=r.sample(range(1,40),3)
            T=[a,b,c,-a-b-c]
            D1=r.randrange(11,50)
            from fractions import Fraction as F
            from math import prod
            from itertools import combinations
            e2=-sum(prod(x) for x in combinations(T,2))
            e3=F(sum(prod(x) for x in combinations(T,3)),2)
            e4=-F(prod(T),3)
            v={z:F(z**4+D1*z**3+e2*z**2+e3*z+e4,prod(z-w for w in T if w!=z)) for z in T}
            if not all(v.values()):continue
            p=[r.randrange(-10,11) for i in range(M+1)]
            p=[x-y for x,y in zip(p,p[::-1])]
            K={(a,b,c):sum((F(1,2) if i==j else 1)*p[i]*p[j]*a**i*b**(j-i)*c**(M-j)
                             for i in range(M+1)for j in range(i,M+1))
                            for a,b,c in product(T,repeat=3)}
            def d(a,b):return K[a,a,b]
            def g(a,b,c):
                if a==b or b==c:return 0 # Arbitrary here: cancels at a=c or b=c in bracket.
                return (K[a,b,c]-d(b,c)-d(b,a))/((a-b)*(c-b))
            def val(S):
                R={z:int(z in S)for z in T}
                J={(a,b):F(R[a]-R[b],b-a) for a in T for b in T if a!=b}
                for a in T:J[a,a]=(R[a]-sum(v[b]*J[a,b]for b in T if b!=a))/v[a]
                return sum(v[a]*v[b]*v[c]*K[a,b,c]*J[a,b]*J[b,c]for a,b,c in product(T,repeat=3))
            a,b=T[:2]
            lhs=(val([a,b])-val([a])-val([b]))/(2*v[a]*v[b])
            rhs=sum(v[c]*(g(a,c,b)-g(b,a,c)-g(a,b,c))for c in T)-2*d(a,b)/(b-a)
            assert lhs==rhs
    print("four-pole coefficient identity, exact rational probes")
if __name__=="__main__":
    checks(); ranks(); fourpole()
