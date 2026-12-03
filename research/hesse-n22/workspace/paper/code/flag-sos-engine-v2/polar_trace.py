"""Three-label conditional volume-polynomial envelope for canonical polar costs."""
import sys
from pathlib import Path
if __name__ == '__main__':
    sys.path.insert(0, str(Path(__file__).resolve().parent))
from fractions import Fraction as F
from polar_cut import p0,p1,p2

def transverse(x,y,z,r,j,k,s,Z):
    alpha=p1+2*p2; beta=p2
    E=Z-(j*(1-y)+k*(1-x)+s*(z-2*r-1+x+y))/2
    return (j*(alpha**2*x+beta**2*z*y+2*alpha*beta*r)
            +k*(alpha**2*y+beta**2*z*x+2*alpha*beta*r)
            +2*(alpha**2-beta**2*z)*E
            +2*(alpha*beta*(x+y)+2*beta**2*r)*Z)
def verify():
    # Rational division giving the rigorous spectral residual bound.
    p=[p0,p1,p2]
    h=[F(1)]+[F(0)]*5
    for i,a in enumerate(p):
        for j,b in enumerate(p):
            h[1+i+j]-=a*b
    chi=[F(-3,8),F(9,4),F(-3),F(1)]
    quot=[F(0)]*3
    for k in (5,4,3):
        quot[k-3]=h[k]
        for i in range(4):h[k-3+i]-=quot[k-3]*chi[i]
    assert sum(abs(a)*3**i for i,a in enumerate(h))<F(1,100000)
    assert sum(abs(a)*3**i for i,a in enumerate(quot))<14
    # Verify the real trilinear Pauli identity by testing a real Hermitian basis.
    # Use Gaussian integer pairs for exact 2x2 complex multiplication.
    zero,one,ii,mi=(0,0),(1,0),(0,1),(0,-1)
    basis=[(one,zero,zero,zero),(zero,zero,zero,one),
           (zero,one,one,zero),(zero,ii,mi,zero)]
    def add(x,y):return x[0]+y[0],x[1]+y[1]
    def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
    def mult(a,b):
        return tuple(add(mul(a[2*i],b[j]),mul(a[2*i+1],b[2+j])) for i in range(2) for j in range(2))
    def tr(a):return add(a[0],a[3])
    from itertools import product
    for a,b,c in product(basis,repeat=3):
        lhs=2*tr(mult(mult(a,b),c))[0]
        rhs=sum(mul(tr(x),tr(mult(y,z)))[0] for x,y,z in ((a,b,c),(b,a,c),(c,a,b)))
        rhs-=mul(mul(tr(a),tr(b)),tr(c))[0]
        assert lhs==rhs
    print('[VERIFIED] Pauli trace reduction and degree-three conditional volume remainder')
if __name__=='__main__':verify()
