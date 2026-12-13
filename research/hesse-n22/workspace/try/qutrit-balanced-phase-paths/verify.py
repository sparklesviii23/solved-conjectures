"""Exact verification of the full two-path certificate for arbitrary balanced phase laws."""
from pathlib import Path
from fractions import Fraction as Q
import sys
here=Path(__file__).parent.resolve()
sys.path.insert(0,str(here.parent/'qutrit-circular-jung'))
import proof
sys.path.insert(0,str(here.parent/'qutrit-path-measurements'))
import check as C
assert __debug__
levels=[(Q(t,d),Q(f,d)) for scale,d,t,f in proof.allfields()]
def bound(g,p):
    if g==0:return Q(0)
    if g==1:return C.sqrt_down(p[0]*p[1])
    if g==3:return C.sqrt_down(Q(3,4))
    assert g==2
    a,b,c=(1-x for x in p)
    candidates=[C.sqrt_down(a*b),C.sqrt_down(3*c/4)]
    for t,f in levels:
        if a*b>=c*t*t:candidates.append(f*C.sqrt_down(c))
    return max(candidates)
C.amplitude=bound
C.rule.cache_clear()
C.V=Q(797,1000)
T=3+6*C.V
assert T>6 and T*(T-6)**2>24
if __name__=="__main__":C.check(here/'path.json.gz')
