"""Five real effects in the common gauge for two pairs of parallel complement rays."""
from fractions import Fraction as F
from itertools import product
from enclose import I, Jet, upper_root

LOW, HIGH = F(19,50), F(21,50)  # Complementary weights 1-c.
CORNER_LEVEL = F(171,200)
VERTICES = tuple(product((LOW,HIGH), repeat=4))

def entries(a,b,sqrt):
    s=a+b
    return b/s, sqrt(a*b*(1-s))/s

def effects(weights,sqrt,flip=False):
    """Output six upper-triangle coordinates in order 00,11,22,01,02,12."""
    a,b,d,e=weights
    zero=a*0
    f,k=entries(a,b,sqrt)
    h,t=entries(d,e,sqrt)
    return [
        [f,zero,1-a-f,zero,k,zero],
        [1-f,zero,f-b,zero,k if flip else -k,zero],
        [zero,zero,a+b+d+e-1,zero,zero,zero],
        [zero,h,1-d-h,zero,zero,t],
        [zero,1-h,h-e,zero,zero,-t],
    ]

def curvature_budget(parts=8):
    """Bound the operator-norm error of interpolation at the four outer vertices
    of a pair square. Subcells tighten derivative enclosures only."""
    width=HIGH-LOW
    scale=width/parts
    maxima=[[F(0),F(0)] for _ in range(2)]
    for i,j in product(range(parts),repeat=2):
        domains=[I.box(LOW+d*scale, LOW+(d+1)*scale) for d in (i,j)]
        for axis in (0,1):
            xs=[Jet(interval,int(n==axis)) for n,interval in enumerate(domains)]
            for q,entry in enumerate(entries(*xs,lambda y:y.sqrt())):
                maxima[q][axis]=max(maxima[q][axis],entry.h.mag())
    diagonal, offdiag=[width**2*sum(row)/8 for row in maxima]
    return upper_root(diagonal**2+offdiag**2)
