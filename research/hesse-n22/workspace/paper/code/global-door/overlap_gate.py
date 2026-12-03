"""Exact seven- and eight-ray overlapping-triple certificates."""
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from verify_selection import determinant_gate

def check(n,u,D):
    score=1+2*u
    determinant_gate(3,n,score,D)
    S2=3*score
    C=(S2-3)**2/4
    m=F(3,n)
    p=3*m
    q=3*m*m
    # The convex quadratic (3-2h)(3-h)+(h-2m)^2 stays positive.
    assert (9+4*m)**2 < 12*(9+4*m*m)
    const=27+12*m*m
    linear=-18-8*m
    bound=C*C*(27-9*p+2*q)/6-2*C*(9-2*p)+12+D*(const+linear*p+12*q)
    slope=C*C*(-F(3,2)+(1+2*m)/3)+4*C+D*(linear+12*(1+2*m))
    assert slope<0 and bound<4*S2
    return str(u),str(4*S2-bound)

if __name__=='__main__':
    print("seven labels (visibility, strict contradiction margin):",check(7,F('0.7934'),F('0.4161')))
    print("eight labels (visibility, strict contradiction margin):",check(8,F('0.7804'),F('0.3911')))
