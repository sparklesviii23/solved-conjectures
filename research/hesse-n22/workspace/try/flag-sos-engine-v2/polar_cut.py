"""Exact triple-polynomial polar majorant on the qutrit Hesse frame."""
from fractions import Fraction as F
from itertools import combinations

# Q[omega], omega^2+omega+1=0, represented by pairs of rationals.
def add(a,b):
    return (a[0]+b[0],a[1]+b[1])
def mul(a,b):
    x,y=a;u,v=b
    return (x*u-y*v,x*v+y*u-y*v)
def conj(a):
    return a[0]-a[1],-a[1]
def scale(M,r):
    return [[(x*r,y*r) for x,y in row] for row in M]
def plus(A,B):
    return [[add(x,y) for x,y in zip(a,b)] for a,b in zip(A,B)]
def times(A,B):
    return [[add(add(mul(row[0],col[0]),mul(row[1],col[1])),mul(row[2],col[2])) for col in zip(*B)] for row in A]
def tr(M):
    x,y=add(add(M[0][0],M[1][1]),M[2][2])
    assert y==0
    return x
I=[[(int(i==j),0) for j in range(3)] for i in range(3)]
p0,p1,p2=map(F,('2.595681','-2.434773','.756177'))
def verify():
    assert p2>0 and p1*p1<4*p0*p2
    P=[]
    for z in range(3):
        unit=[(1,0),(0,1),(-1,-1)]
        vec=[(0,0),unit[z],mul((-1,0),unit[(2*z)%3])]
        for x in range(3):
            V=vec[x:]+vec[:x]
            P.append(scale([[mul(a,conj(b)) for b in V] for a in V],F(1,2)))
    total=0
    bound=[scale(I,0) for _ in P]
    for inds in combinations(range(9),3):
        i,j,k=inds
        L=plus(plus(P[i],P[j]),P[k])
        L2=times(L,L)
        det=(tr(L)**3-3*tr(L)*tr(L2)+2*tr(times(L2,L)))/6
        assert det in (0,F(3,8))
        if not det:
            continue
        w=det/27
        total+=w
        p=plus(plus(scale(I,p0),scale(L,p1)),scale(L2,p2))
        p_sq=times(p,p)
        # diag((I-Gp(G)^2)^2) = 1 + tr(P_i [L p(L)^4 - 2p(L)^2]).
        residual=plus(times(L,times(p_sq,p_sq)),scale(p_sq,-2))
        for a in inds:
            E=times(times(p,P[a]),p)
            r=1+tr(times(P[a],residual))
            assert r>=0
            bound[a]=plus(bound[a],scale(plus(scale(E,F(51,50)),scale(I,51*r)),w))
    assert total==1
    costs=[]
    for proj,raw in zip(P,bound):
        Q=plus(I,scale(proj,-1))
        restricted=scale(times(times(Q,raw),Q),3) # conditional on a
        c=tr(restricted)/2
        assert restricted==scale(Q,c)
        costs.append(c)
    assert len(set(costs))==1 and F(69,1000)<costs[0]<F(71,1000)<F(1,12)
    # Exact Hesse cubic isolates its visibility above .793 and below .793129.
    def f(t):return 72*t**3-36*t*t-18*t+1
    assert f(F('.793'))<0<f(F('.793129'))
    assert costs[0]>(1-F('.793'))/3
    print('[VERIFIED] conditional Hesse polar cost majorant =',costs[0],'; strictly below 1/12')
if __name__=='__main__':verify()
