"""Integer homogeneous forms. Gaussian matrices are split into real and imaginary arrays."""
from itertools import permutations,combinations,combinations_with_replacement
from math import comb,factorial,lcm
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
assert __debug__
path=Path(__file__).resolve().parent
coeff=json.loads((path.parent/'qutrit-pure-symmetric-cone'/'coeff.json').read_text())
assert len(coeff)==435 and min(coeff[135:])>=0
a0=20687
D0=300000
V0=D0-3*a0
dims=[1,1,4,4,2,2]+[3]*36+([3,3,6,6]*3)+[1]*3+[3]*6
assert len(dims)==63
pairs=list(combinations_with_replacement(range(19),2))
def scal(x,a):return [z*a for z in x]
def sub(x,y,a=1):return [u-a*v for u,v in zip(x,y)]
def add(x,y,a=1):return [u+a*v for u,v in zip(x,y)]
def shift(x,a):
    h=x.copy()
    for k in [0,4,8]:h[k]+=a
    return h
def mul(A,u):return scal(A[0],u),scal(A[1],u)
def kron(A,B,sgn=-1):
    a,b=A
    c,d=B
    n=3 if len(a)==9 else 2
    assert len(a)==len(b)==n*n and len(c)==len(d)==4
    return [a[i*n+j]*c[2*k+l]+sgn*b[i*n+j]*d[2*k+l]
            for i in range(n)for k in range(2)for j in range(n)for l in range(2)]
def minors(A):
    a,b=A
    ix=[1,2,0];jx=[2,0,1]
    def u(i,j):return a[i]*a[j]-b[i]*b[j]
    return [u(3*i+k,3*j+l)-u(3*i+l,3*j+k)for i,j in zip(ix,jx)for k,l in zip(ix,jx)]
def generate(t,X):
    # t = tan(angle/2), q+ = (2t,1-t^2,0)/(1+t^2).
    U=1+t*t;C=1-t*t;S=2*t
    D=D0*U*U
    q=X[0]
    E=[([q*D]+[0]*8,[0]*9)]
    price=[q]
    planes=[]
    for i,sgn in [(1,1),(5,-1)]:
        a,b,c,d=X[i:i+4]
        h,k,l=C,-sgn*S,sgn*U
        price.append(a+b)
        planes.append(([D*a,D*c,D*c,D*b],[0,D*d,-D*d,0]))
        E.append(mul(([a*h*h,a*h*k,c*h*l,a*h*k,a*k*k,c*k*l,c*h*l,c*k*l,b*l*l],
                       [0,0,d*h*l,0,0,d*k*l,-d*h*l,-d*k*l,0]),D0))
    k,l,m,n,o,p,r,s,g,f=X[9:]
    Y=mul(([k,m,o,m,l,r,o,r,-k-l],[0,n,p,-n,0,s,-p,-s,0]),D)
    B=[(shift(z,-a0*U*U*h),v)for (z,v),h in zip(E,price)]
    def test(X,Y,u):
        return shift(sub(X[0],Y[0]),u),sub(X[1],Y[1])
    R=[test(B[i],B[j],V0*U*U*price[j])for i,j in permutations(range(3),2)]
    R.extend(test(z,Y,-D*u)for z,u in zip(B,[g,f,-g-f]))
    for i in [1,5]:yield [D*D*(X[i]*X[i+1]-X[i+2]**2-X[i+3]**2)]
    yield kron(*planes)
    yield kron(*planes,1)
    for L in planes:yield scal(L[0],D*q)
    for j,L in enumerate(R):
        yield minors(L)
        yield scal(L[0],D*q)
        if j<6:
            for i in [1,2,5,6]:yield scal(L[0],D*X[i])
        else:
            for M in planes:yield kron(L,M)
    tr=[sum(A[0][::4])for A in R[6:]]
    for i,j in combinations(range(3),2):yield [tr[i]*tr[j]]
    for i,j in permutations(range(3),2):yield scal(R[j+6][0],tr[i])
def probe(i,j):
    X=[0]*19;X[i]=1;X[j]=1
    return X
def raw(t,X):
    Z=list(generate(t,X))
    assert list(map(len,Z))==[k*k for k in dims]
    return [a for row in Z for a in row]
def products(x):
    for i in range(len(x)):yield i,i,0
    for i in range(len(x)):
        for j in range(i):
            for m in (-1,1):yield i,j,m
@lru_cache(maxsize=1)
def kernel():
    def matrix(n,w):
        k=[[0]*n for _ in range(n)]
        for (i,j,m),c in zip(products(range(n)),w):
            k[i][i]+=c
            k[j][j]+=c*m*m
            k[i][j]+=c*m;k[j][i]+=c*m
        return k
    G=[matrix(8,coeff[k:k+64]) for k in (135,199,263)]
    J=[]
    h=327
    for k in range(3,7):
        for j in range(k//2+1):
            J.append((k,matrix(3,coeff[h:h+9])))
            h+=9
    assert h==435
    return G,J
def score(t,X):
    U=1+t*t;C=1-t*t;S=2*t
    x=F(S*S,U*U);r=F(S*C,U*U)
    p=2*x/F(637415,10**6)-1
    H=[1,p]
    while len(H)<5:H.append(2*p*H[-1]-H[-2])
    s=X[0]
    out=0
    for i in (1,5):
        a,b,c,d=X[i:i+4]
        for j,h in enumerate(H):
            for k,v in enumerate([s*s,s*a,s*b,a*a,a*b,b*b,c*c+d*d]):
                out+=h*v*sum(u*m for u,m in zip(coeff[j*27+k*3:j*27+k*3+3],[x-F(1,3),-r,(1-x)/2]))
    G,J=kernel()
    L=[s,X[1],X[2]];R=[s,X[5],X[6]]
    for m,(w,cc) in enumerate([(-1,-1),(F(1,2),2),(1,2)]):
        # The complementary direction eta_2 is -eta_1.
        for a,b in product2:
            g=G[m]
            fac=g[a][b]+p*(g[a+4][b]+g[a][b+4])+p*p*g[a+4][b+4]
            out-=fac*(w*L[a]*R[b]if a<3 else cc*(X[3]*X[7]+X[4]*X[8]))
    for k,J0 in J:
        out-=(-1)**k*sum(J0[i][j]*L[i]*R[j]for i in range(3)for j in range(3))
    return out/F(10**10)
product2=[(i,j)for i in range(3)for j in range(3)]+[(3,3)]
def interpolate(n):
    # Rows of n! times the map from values at 0,...,n to power coefficients.
    rows=[]
    for j in range(n+1):
        p=[(-1)**(n-j)*comb(n,j)]
        for k in range(n+1):
            if k!=j:p=add(scal(p+[0],-k),[0]+p)
        rows.append(p)
    V=list(zip(*rows))
    assert all(sum(a*j**p for j,a in enumerate(r))==factorial(n)*(p==h)for h,r in enumerate(V)for p in range(n+1))
    return V
def polar(t,fun):
    y=[fun(t,probe(i,i))for i in range(19)]
    for i,j in pairs:
        yield scal(y[i],2) if i==j else sub(sub(fun(t,probe(i,j)),y[i]),y[j])
@lru_cache(None)
def tables():
    K=[]
    for t in range(9):
        A=list(polar(t,raw))
        K.append([[(j,k) for j,k in enumerate(r) if k]for r in A])
    # Compute only the nonzero part of the score.
    M=[]
    for t in range(21):
        def calc(t,X):
            if X[:9]==[0]*9:return [F(0)]
            return [score(t,X)*(1+t*t)**10]
        y=[calc(t,probe(i,i))[0]for i in range(9)]
        G=[0 if j>8 else 2*y[i] if i==j else calc(t,probe(i,j))[0]-y[i]-y[j]for i,j in pairs]
        M.append(G)
    v=interpolate(20)
    mm=[[sum(c*z for c,z in zip(row,col)) if col[0]or any(col) else 0 for col in zip(*M)]for row in v]
    T=lcm(*(a.denominator for m in mm for a in m))*factorial(20)
    scoreint=[[int(a*T//factorial(20)) for a in r]for r in mm]
    return K,interpolate(8),scoreint,T
if __name__=="__main__":
    K,V,M,T=tables()
    print("grid",len(K),len(K[0]),"sparse",sum(len(r)for k in K for r in k))
    print("scale",T)
