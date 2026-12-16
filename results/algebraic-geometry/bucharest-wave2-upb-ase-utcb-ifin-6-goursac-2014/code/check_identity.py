"""Exact check (rational arithmetic) of the identity used in notes.md:
on the locus z2 = R^{-1}(0;z1),  det JF = det(dF2/dz2) * det JG(z1),
G(z1) = F1(z1, R^{-1}(0;z1)).  Random examples with n=2, n'=1 and n=3, n'=1,2
built as F = L o T where T is triangular (so R(.;z1) is invertible)."""
import random, sys
from fractions import Fraction as Q
random.seed(5)
# polynomials as dict: exponent tuple -> coeff
def padd(a,b):
    r=dict(a)
    for k,v in b.items(): r[k]=r.get(k,0)+v
    return {k:v for k,v in r.items() if v!=0}
def pmul(a,b):
    r={}
    for k1,v1 in a.items():
        for k2,v2 in b.items():
            k=tuple(x+y for x,y in zip(k1,k2)); r[k]=r.get(k,0)+v1*v2
    return {k:v for k,v in r.items() if v!=0}
def pconst(c,n): return {tuple([0]*n):Q(c)} if c!=0 else {}
def pvar(i,n): return {tuple(1 if j==i else 0 for j in range(n)):Q(1)}
def pdiff(a,i):
    r={}
    for k,v in a.items():
        if k[i]>0:
            kk=list(k); kk[i]-=1; r[tuple(kk)]=r.get(tuple(kk),0)+v*k[i]
    return r
def peval(a,x):
    s=Q(0)
    for k,v in a.items():
        t=v
        for xi,e in zip(x,k): t*=Q(xi)**e
        s+=t
    return s
def rpoly(n,vars_,deg):
    p={}
    for _ in range(3):
        k=[0]*n
        for _ in range(random.randint(0,deg)):
            k[random.choice(vars_)]+=1
        p=padd(p,{tuple(k):Q(random.randint(-3,3))})
    return p
def det(M):
    M=[r[:] for r in M]; n=len(M); d=Q(1)
    for i in range(n):
        piv=next((r for r in range(i,n) if M[r][i]!=0),None)
        if piv is None: return Q(0)
        if piv!=i: M[i],M[piv]=M[piv],M[i]; d=-d
        d*=M[i][i]
        for r in range(i+1,n):
            f=M[r][i]/M[i][i]
            for c in range(i,n): M[r][c]-=f*M[i][c]
    return d
def check(n,npr):
    # z2-block: H(z1,z2) = (z1, F2) with F2 triangular-in-z2 (invertible for each z1)
    # F2_j = z2_j + poly(z1, z2_{j+1..})  ; F1 arbitrary
    F=[None]*n
    for j in range(npr,n):
        F[j]=padd(pvar(j,n), rpoly(n, list(range(npr))+list(range(j+1,n)), 2))
    for i in range(npr):
        F[i]=padd(pvar(i,n), rpoly(n, list(range(n)), 2))
    J=[[pdiff(F[i],k) for k in range(n)] for i in range(n)]
    detJ = None
    for _ in range(5):
        z1=[Q(random.randint(-4,4),random.randint(1,3)) for _ in range(npr)]
        # solve F2(z1,z2)=0 by back substitution (triangular)
        z=z1+[Q(0)]*(n-npr)
        for j in reversed(range(npr,n)):
            # F2_j = z_j + p(z1, z_{>j}) = 0
            rest=padd(F[j],{k:-v for k,v in pvar(j,n).items()})
            z[j]=-peval(rest,z)
        # dz2/dz1 = -D^{-1} C ; JG = A + B dz2/dz1 ; numerically compare det JF vs det D * det JG
        Jv=[[peval(J[i][k],z) for k in range(n)] for i in range(n)]
        A=[[Jv[i][k] for k in range(npr)] for i in range(npr)]
        B=[[Jv[i][k] for k in range(npr,n)] for i in range(npr)]
        C=[[Jv[i][k] for k in range(npr)] for i in range(npr,n)]
        D=[[Jv[i][k] for k in range(npr,n)] for i in range(npr,n)]
        # solve D X = C  (X = D^{-1}C) by Gaussian elimination
        m=n-npr
        Aug=[D[i][:]+C[i][:] for i in range(m)]
        for i in range(m):
            piv=next(r for r in range(i,m) if Aug[r][i]!=0)
            Aug[i],Aug[piv]=Aug[piv],Aug[i]
            f=Aug[i][i]; Aug[i]=[x/f for x in Aug[i]]
            for r in range(m):
                if r!=i and Aug[r][i]!=0:
                    g=Aug[r][i]; Aug[r]=[x-g*y for x,y in zip(Aug[r],Aug[i])]
        X=[row[m:] for row in Aug]
        JG=[[A[i][k]-sum(B[i][l]*X[l][k] for l in range(m)) for k in range(npr)] for i in range(npr)]
        lhs=det(Jv); rhs=det(D)*det(JG)
        assert lhs==rhs, (lhs,rhs)
    return True
cnt=0
for n,npr in [(2,1),(3,1),(3,2),(4,2)]:
    for _ in range(30): check(n,npr); cnt+=1
print("identity det JF = det D * det JG verified exactly on",cnt,"random systems x 5 points")
