"""Exact auxiliary identities for the cost-pivot and middle-band calculations."""
from fractions import Fraction as F
from itertools import product
from verify_dual_polar import I

def run():
    # Aggregate ellipse bound, using x-weighted pair moments:
    # Gram squared-difference mass = d(u-z), total mass = d^2 u.
    for d in (3,4):
        for u,z,m in product(map(F,range(3)),repeat=3):
            lhs=(2+u+z)/2-m+(d*u-(u-z))/4
            assert lhs==1-m+(d+1)*u/4+3*z/4
        # The raw reduced auxiliary cost, plus the white-cost bound.
        for l in map(F,range(3)):
            assert ((1-l)+(2*l-1)/d-F(1,d))/(d-2)==(1-l)/d
    # Polarization: the reduced auxiliary cost identity is complex-bilinear
    # with the two cyclic trace terms kept distinct. Test every pair of
    # matrix units. Unitary covariance puts the pivot on coordinate zero.
    for d in (3,4):
        for i,j,k,l in product(range(d),repeat=4):
            s=int(i==j); tx=int(k==l)
            a=int(i==j==0); y=int(k==l==0)
            ax=int(j==k and i==l)
            qax=int(ax and i!=0 and j!=0)
            lhs=(s-a)*(tx-y)-qax
            rhs=s*tx-ax-a*tx-s*y+int(ax and i==0)+int(ax and j==0)
            assert lhs==rhs
    # Restricted two-ray difference has det=-ab/(1-x) and
    # trace=(a-b)/(1-x). Check the numerator of its spread squared.
    for a,b,x in product(map(F,range(3)),repeat=3):
        assert (a-b)**2+4*a*b*(1-x)==(a+b)**2*(1-x)+x*(a-b)**2
    # The whole mean shift in qutrit anti-ray cost is linear in alpha.
    for w,al in product(map(F,range(3)),repeat=2):
        L=(1+al)/2
        assert 1-w*(1-L)-(1-w)*(1+L)/2==(1+w+(3*w-1)*al)/4
    # A real tetrahedral frame with independently visible helicity in its costs.
    ns=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
    for i,n in enumerate(ns):
        for j,m in enumerate(ns):
            assert sum(a*b for a,b in zip(n,m))==(3 if i==j else -1)
        for a in range(3):
            for b in range(3):
                assert sum(k[a]*k[b] for k in ns)==4*(a==b)
    # Selected triple Gram = (4I-J)/3. Its square root = (2I-J/3)/sqrt3.
    for i,j in product(range(3),repeat=2):
        val=sum((2*(i==k)-F(1,3))*(2*(k==j)-F(1,3)) for k in range(3))/3
        assert val==(4*(i==j)-1)*F(1,3)
    assert (2-F(1,3))**2/3==F(25,27)
    assert 1-3*(1-F(25,27))/2==F(8,9)
    w=I(F(2,3)).sqrt();u=F('.757')
    alpha=(u-(1+w)/4)/(1-u+(3*w-1)/4)
    cross=u-(1-u)*alpha
    binarysq=F(2,9)+F(2,3)*alpha*alpha
    assert binarysq.hi<(cross*cross).lo and cross.hi<F(8,9)
    for a in map(F,range(3)):
        c=F(-1,3)
        assert (1-c*c)/4+a*a*(1-c)/2==F(2,9)+F(2,3)*a*a
    # Probability and trace/cost envelope of the rare-label family.
    for d in (3,4):
        for e in map(F,('1/9','1/100')):
            p=1/(1+(d-e)*e)
            assert 1-p<=d*e and 1/p<=1+d*e
    print('Real tetrahedron polar visibility at least 8/9 throughout; '
          'binary is strictly below the paired-frame crossover there.')
