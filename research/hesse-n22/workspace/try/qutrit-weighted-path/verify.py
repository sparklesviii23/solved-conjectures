"""Discarded 0.7984 test. Incomplete label-count constraints. Not a POVM certificate."""
"""Verify the disk lemma and all path mixtures. Standard library only."""
import sys,json,gzip
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here),str(here.parent/'qutrit-path-measurements')]
import cover,check,audit
REL=Q(59,1000);LOW=Q(89394,100000);V=Q(499,625)
assert V==Q('.7984')
assert (3+6*V)*(6*V-3)**2>24
def amp(g,p):
    assert g in (0,1,2)
    if g==0:return Q(0)
    if g==1:return check.sqrt_down(p[0]*p[1])
    a,b,c=(1-x for x in p)
    f=a*b+c
    if c==0:return check.sqrt_down(f)
    if a*b==0:return check.sqrt_down(3*c)/2
    assert a*b==REL**2*f
    return check.sqrt_down(f)*LOW
def amp2(n,u):
    x,y,z=u
    assert 0<=n<=2
    if n==0:return Q(0)
    if n==1 or z==1:return audit.floorroot(x*y)
    if x==1 or y==1:return audit.floorroot(3*(1-z))/2
    assert 1000000*(1-x)*(1-y)==3481*x*y
    return Q('0.89394')*audit.floorroot(x*y)
def main(path):
    assert check.V>V
    check.V=V
    check.amplitude=amp
    check.rule.cache_clear()
    check.check(path)
if __name__=="__main__":
    cover.run(32,59000,893940)
    main(sys.argv[1] if len(sys.argv)>1 else 'weighted.json.gz')
