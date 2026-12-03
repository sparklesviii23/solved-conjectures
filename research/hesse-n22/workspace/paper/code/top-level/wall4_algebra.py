"""Exact small-frame checks for the exterior-product calculation in dimension four."""
from fractions import Fraction as Q
from itertools import product

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def outer(x):return [[a*b for b in x] for a in x]
def times(A,k):return [[a*k for a in row] for row in A]
def add(*args):return [[sum(z) for z in zip(*rows)] for rows in zip(*args)]
def mm(A,B):return [[dot(row,col) for col in zip(*B)] for row in A]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def minor(rows,k):
    a,b,c=[[x for j,x in enumerate(row) if j!=k] for row in rows]
    return (-1)**k*sum(a[j]*(b[(j+1)%3]*c[(j+2)%3]-c[(j+1)%3]*b[(j+2)%3]) for j in range(3))

def verify(A,g):
    I=[[Q(i==j) for j in range(4)] for i in range(4)]
    vectors=I+[[1,1,0,0],[1,-1,0,0]]
    rays=[times(outer(v),Q(1,dot(v,v))) for v in vectors]
    prob=[Q(1,8),Q(1,8),Q(1,4),Q(1,4),Q(1,8),Q(1,8)]
    assert add(*(times(X,p) for X,p in zip(rays,prob)))==times(I,Q(1,4))
    raw=times(I,0)
    fresh=times(I,0)
    gains=[times(I,0) for _ in rays]
    for ids in product(range(6),repeat=3):
        vs=[vectors[k] for k in ids]
        n=[minor(vs,k) for k in range(4)]
        if not any(n):continue
        line=times(outer(n),Q(1,dot(n,n)))
        P=add(I,times(line,-1))
        D=Q(dot(n,n),dot(vs[0],vs[0])*dot(vs[1],vs[1])*dot(vs[2],vs[2]))
        K=times(line,D)
        mass=prob[ids[0]]*prob[ids[1]]*prob[ids[2]]
        raw=add(raw,times(line,mass*D*tr(mm(line,rays[0]))))
        fresh=add(fresh,times(K,-g*mass))
        for label,(W,p) in enumerate(zip(rays,prob)):
            t=tr(mm(line,W))
            B=times(add(times(mm(mm(P,W),P),A),times(P,(A+g)*t),times(line,g*t)),D)
            assert B==add(times(W,D*A),times(add(mm(K,W),mm(W,K)),-A),times(I,(A+g)*D*t))
            weight=mass*p
            gains[label]=add(gains[label],times(B,weight))
            give=times(add(times(K,g),times(B,-1)),weight/3)
            for k in ids:gains[k]=add(gains[k],give)
    expected=add(times(rays[0],Q(3,64)),times(add(rays[0],rays[1]),Q(3,128)))
    assert raw==expected and raw[1][1]!=raw[2][2]
    for G,X,p in zip(gains,rays,prob):
        assert add(G,times(fresh,p))==times(add(X,times(I,-Q(1,4))),p*(A-g)/8)
