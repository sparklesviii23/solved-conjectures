"""Additional integer/rational checks of the simultaneous amplitude certificate."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gain as v
from fractions import Fraction as F
from itertools import product, permutations
from math import comb, factorial, lcm
from functools import lru_cache

if not __debug__:raise RuntimeError('Assertions required')
S=v.SCALE

def scalar(p,x,y,z,d):
    return sum(c*x**a*y**b*z**k*d**l for (a,b,k,l),c in p.items())

def bernstein(f,variables):
    # Evaluate a tensor Bernstein expansion by three ordinary binomial sums.
    T=[[comb(4,j)*x**j*(1-x)**(4-j) for j in range(5)] for x in variables]
    return [sum(c[l]*T[0][i]*T[1][j]*T[2][k] for (i,j,k),c in zip(v.GRID,f)) for l in range(3)]

def audit_tensor():
    g=v.global_coefficients()
    p=(F(2,7),F(4,9),F(5,11))
    for side in product(range(2),repeat=3):
        h=g
        for axis in (2,1,0):h=v.half(h,axis,side[axis])
        a=bernstein(h,p)
        b=bernstein(g,tuple((r+u)/2 for r,u in zip(p,side)))
        assert all(0<=j-k<=3 for j,k in zip(a,b))
        for d in [F(0),F(1,7),F(1)]:
            f=sum(x*d**j for j,x in enumerate(a))/S
            x,y,z=((r+u)/2 for r,u in zip(p,side))
            for w in [v.WL,v.WH]:
                assert 0<=f-scalar(w,x,y,z,d)<=F(13,S)
    print("tensor conversion and child restrictions checked at rational points")

def independent_bound():
    # Build homogeneous control net via polarization on the *original* weights.
    # vertices have coordinates (0,1/2,1/2), (1/2,0,1/2), (1/2,1/2,0).
    # All coefficients are normalized by the SAME multiplier.
    L,H,q=v.ALOW,v.AHIGH,v.QLOW
    data=[]
    for t in v.SIMP:
        labels=sum(([j]*r for j,r in enumerate(t)),[])
        C=[F(0)]*5
        for seq in permutations(labels):
            a,b,c,d=[[F(i!=j,2) for i in range(3)] for j in seq]
            C[0]+=H**2-2*L*(a[0]*b[1]+a[1]*b[2]+a[2]*b[0])+2*a[0]*b[1]*c[2]
            for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]:C[i+1]+=a[j]*b[j]*c[k]*d[k]
            C[4]+=2*q*a[0]*b[1]*c[2]
        data.append(C)
    mult=lcm(*(x.denominator for C in data for x in C))
    return [[int(v*mult) for v in C] for C in data]

def independent_children():
    # Substitute u_i = sum_j M_ij t_j in each parent polynomial in the power basis.
    children=[((2,0,0),(1,1,0),(1,0,1)),((0,2,0),(0,1,1),(1,1,0)),
              ((0,0,2),(1,0,1),(0,1,1)),((1,1,0),(1,0,1),(0,1,1))]
    def mult(t):return 24//(factorial(t[0])*factorial(t[1])*factorial(t[2]))
    for mat in children:
        result=[[] for _ in v.SIMP]
        for j,t in enumerate(v.SIMP):
            mon=v.Poly(mult(t))
            for k in range(3):
                mon*=sum(x*row[k] for x,row in zip((v.X,v.Y,v.Z),mat))**t[k]
            for (a,b,c,h),val in mon.items():
                assert h==0
                x=val/mult((a,b,c))
                assert x==int(x)
                result[v.SIMP.index((a,b,c))].append((j,int(x)))
        yield result

NET=independent_bound()
TRANS=list(independent_children())

def audit_simplices():
    old=v.contact_limit
    points=set()
    def trace(pt):
        u=old(pt)
        if u is not None:points.add((pt,u))
        return u
    trace.cache_info=old.cache_info
    v.contact_limit=trace
    v.check_global()
    calls=0
    def check(a,b,u,depth):
        nonlocal calls
        calls+=1
        if all(j<0 or k>0 and j*j*S<=u*k*k for j,k in zip(a,b)):return
        assert depth>0
        for m in TRANS:
            def sub(w):return [sum(c*w[h] for h,c in row) for row in m]
            check(sub(a),sub(b),u,depth-1)
    for (x,y,z),u in sorted(points):
        a=[S*m+x*i+y*j+z*k for m,i,j,k,b in NET]
        b=[S*r[4] for r in NET]
        check(a,b,u,35)
    print(len(points),"finite simplex bounds independently confirmed in",calls,"triangles")

def probabilities():
    # Rational Gram frame given by three bases with different weights.
    def reflect(x):
        d=sum(t*t for t in x)
        return [[F(i==j)-F(2*x[i]*x[j],d) for j in range(3)] for i in range(3)]
    def dot(u,w):return sum(a*b for a,b in zip(u,w))
    V=reflect((1,2,4))+reflect((1,3,-2))+reflect((-2,5,7))
    p=[F(i,18) for i in (1,2,3) for _ in range(3)]
    g=[[dot(a,b) for b in V] for a in V]
    assert all(sum(p[k]*g[i][k]*g[k][j] for k in range(9))==g[i][j]/3 for i,j in product(range(9),repeat=2))
    t=[F() for _ in range(12)]
    for i,j,k in product(range(9),repeat=3):
        x,y,z=g[j][k]**2,g[k][i]**2,g[i][j]**2
        d=1-x-y-z+2*g[i][j]*g[j][k]*g[k][i]
        same=int(k==j)+int(i==k)+int(i==j)
        for h,val in enumerate([(x+y+z-1)/3,d-(1-x)/3,
            (x-F(1,4))*(d-(1-x)/3),(x-F(1,4))*(y+z-F(2,3)),
            (x-F(1,4))**2*(d-(1-x)/3),(x-F(1,4))**2*(y+z-F(2,3)),
            (x-F(1,4))**3*(d-(1-x)/3),(x-F(1,4))**3*(y+z-F(2,3)),
            same*((x+y+z)/3-F(5,9)), x*x-F(1,6), F(same,3)-F(1,9),
            (v.WL if same==0 else v.AL if same==1 else v.Poly()).at(
                (x if x!=1 else y) if same==1 else x,y,z,d)]):
            t[h]+=p[i]*p[j]*p[k]*val
    assert t[:9]==[0]*9 and t[9]>0 and t[10]>0
    assert t[11]>=F(251,1000)*t[9]+F(25951,40000)*t[10]
    print("rational nine-ray moment signs and cancellations checked")

audit_tensor()
audit_simplices()
probabilities()
print('PASS')
