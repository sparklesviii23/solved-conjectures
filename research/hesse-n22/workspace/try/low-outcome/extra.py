"""Rational checks for the lifting and low-trace estimates."""
from fractions import Fraction as Q
from itertools import permutations
from math import prod

def determinant(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*
               prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def verify():
    # Scaled Gram of a regular simplex on the orthogonal complement of the flag.
    for d in (3,4):
        G=[[Q(int(i==j))-Q(1,d) for j in range(d)] for i in range(d)]
        assert all(sum(G[i][k]*G[k][j] for k in range(d))==G[i][j]
                   for i in range(d) for j in range(d))
        assert determinant(G)==0
        assert all(determinant([[G[i][j] for j in range(d) if j!=a]
                                for i in range(d) if i!=a])==Q(1,d) for a in range(d))
        assert determinant([[v*v for v in row] for row in G])>0
        # A subset of d normalized simplex rays has constant diagonal Gram
        # spectral projectors, ranks d-1 and 1, with eigenvalues (d+1)/d,1/d.
        normalized=[[Q(1) if i==j else -Q(1,d) for j in range(d)] for i in range(d)]
        assert all(sum(row)==Q(1,d) for row in normalized)
        assert all(normalized[i][j]==Q(d+1,d)*(int(i==j)-Q(1,d))+Q(1,d*d)
                   for i in range(d) for j in range(d))
        # Optimum distinct-label score exceeds d-1 (even sqrt(d+1)>=2 suffices).
        assert (2*(d-1)+1)**2>(d-1)*d*d
    for d,w,v,u in [(3,Q(82,100),Q(807,1000),Q(659,1000)),
                    (3,Q(807,1000),Q(794,1000),Q(659,1000)),
                    (4,Q(8,10),Q(783,1000),Q(556,1000))]:
        t=Q(1,2500)
        assert (2/u-1)*5*t < (1-v/w)/d and 1-v/w>t
    # The conjugated Gram defect of the two compressed columns has diagonals
    # x/(1+x), and off-diagonal modulus x/(1+x): positive of rank <=1.
    # Welch bound for the symmetric square and the pair coupling mass.
    assert Q(3**2,6)==Q(3,2)
    assert (3-Q(3,2))/6==Q(1,4)
    s=Q(4,9)
    assert 2/(3*(1+Q(1,2)))==s and s<1-s
    # Equality of the signal and scalar coefficients is rational in w;
    # clear denominators, or interpolate the degree <= 2 identities.
    def lift(w):return (11*w+4)/(24-9*w)
    for w in (Q(0),Q(1,2),Q(1)):
        v=lift(w)
        q=(1-v)/4
        lam=q/(1-s)
        assert lam*s+(1-lam)*w==v
        assert (1-lam)*(1-w)/3==q
    # f increasing, bottom flag slack >=1-3q-lambda for w >= 0.659.
    assert 11*24+9*4>0
    qmax=(1-lift(Q(659,1000)))/4
    assert 3*qmax+qmax/(1-s)<1
    # Trine-plus-flag volume-constrained optimum, smaller root. Reduce the
    # equation (2-7q)^2=3-6q symbolically for q=(11-6 sqrt(2))/49.
    assert (11*11+72)-22*11+49==0 and -2*11*6+22*6==0
    assert 0<11-6*Q(3,2) and 7*Q(11,49)<2
    # Weighted Jung argument in real dimension 3, and dominant-label branches.
    assert Q(816,1000)**2<Q(2,3) and Q(1,4)-Q(1,3)*(1-Q(1,4))==0
    for d,w,s,v in [(3,Q(816,1000),Q(1,2),Q(76,100)),
                    (4,Q(660,1000),Q(4,9),Q(62,100))]:
        b=1-d*(1-w)*(1-s)/((d-1)*(1-s)+1-w)
        eps=Q(1,10**12)
        h=Q(1,10**8)
        tilt=Q(1,10**4)+h
        assert Q(1,10**4)**2==h
        lam=v/b
        assert (1-lam)/d>v*tilt
        assert (d-1+eps)*((1-lam)/d+v*tilt)+eps/h+eps/d<1-lam
    # Isolate cos(pi/9) by strict monotonicity of 8x^3-6x-1 on (1/2,1).
    tlo,thi=Q(79312841385727,10**14),Q(79312841385728,10**14)
    def poly(t):
        x=(6*t-1)/4
        return 8*x**3-6*x-1
    assert poly(tlo)<0<poly(thi)
    # Hesse threshold root identified in the fixed Milestone 1 certificate.
    def h(v):
        return ((((((1326634929*v-1571541750)*v+13239855)*v+342101772)*v-456705)*v-14959926)*v-384191)
    hlo,hhi=Q(78233002283305,10**14),Q(78233002283306,10**14)
    assert h(hlo)*h(hhi)<0
    assert thi<Q(7932,10000) and hhi<Q(78234,100000)
    assert Q(277024539448,10**13)<hlo-lift(thi)<hhi-lift(tlo)<Q(277024539449,10**13)
    print("Flag lifting, Hesse comparisons, small effects and volume obstruction passed.")
