"""Rational real-tetrahedron check of the geometric cut and moment normalizations."""
from fractions import Fraction as F
from itertools import product


def check(mutation=''):
    R=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    c=F(3,4) if mutation!='weight' else F(2,3)
    P=[[[F(v[i]*v[j],3) for j in range(3)] for i in range(3)] for v in R]
    for i,j in product(range(3),repeat=2):
        assert sum(c*p[i][j] for p in P)==int(i==j)
        # M2 vec(I) = vec(I) since real P^2=P.
        assert sum(c*p[i][a]*p[j][a] for p in P for a in range(3))==int(i==j)
    def inner(A,B):
        return sum(A[i][j]*B[i][j] for i,j in product(range(3),repeat=2))
    Q=[[[p[i][j]-F(int(i==j),3) for j in range(3)] for i in range(3)] for p in P]
    # Nonzero covariance spectrum equals that of the weighted Gram.
    lam=F(2,3) if mutation!='covariance' else F(1,2)
    assert all(c*inner(q,b)==lam*(int(i==j)-F(1,4)) for i,q in enumerate(Q) for j,b in enumerate(Q))
    upper=F(1,3)+lam*F(2,3)
    assert sum(c*inner(p,P[0])**2 for p in P)==upper==F(7,9)
    t=[1-inner(p,P[0]) for p in P[1:]]
    assert sum(c for _ in t)==(2 if mutation=='mass' else 3-c)
    assert sum(c*z for z in t)==2
    assert sum(c*(1-z) for z in t)==1-c
    assert sum(c*z*(1-z) for z in t)==1-upper>F(43253,1586506)


def pinching_example(mutation=''):
    # Add a coordinate ONB to a light copy of the real tetrahedron.
    eps=F(1,50)
    weight=eps*F(3,4)
    cost_scale=1/(2*eps) if mutation!='scale' else F(1,2)
    assert 4*weight*2*cost_scale==3
    # Basis labels have zero cost. For each axis the remaining cost functional
    # is eps*cost_scale times the geometric tetrahedral defect from check().
    axis_overlaps=[1,0,0]+[F(1,3)]*4
    weights=[1-eps]*3+[weight]*4
    geometric=1-sum(w*t*t for w,t in zip(weights,axis_overlaps))
    assert geometric==F(1,75)<F(43253,1586506)
    assert eps*cost_scale*F(2,9)==F(1,9)>F(43253,1586506)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Assertions required')
    check()
    pinching_example()
    for m in ('mass','weight','covariance','scale'):
        try: check(m); pinching_example(m)
        except AssertionError: continue
        raise RuntimeError('Undetected mutation '+m)
    print('exact: tetrahedron lambda_max(M2)=1, min J=2/9, pivot-excluded mass=9/4; mixed frame J_geo(e1)=1/75, min J_Y=1/9 at S=3; 4/4 mutations rejected')
