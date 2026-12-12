"""Diagnostic only. Recover the older absolute-value estimate on the first band."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay as p
from fractions import Fraction as Q
p.rad=1
p.M.exact_bound=p.M.bound
# For the unaltered candidate, compute the previous L and r estimates using the
# same checked table and coefficients. Do not treat this as the theorem replay.
code=Path(p.__file__).read_text()
s=code[code.index('def check(fn):'):code.index("if __name__")]
s=s[:s.index('    L=T[0]')]+'''    L=(T[0]+T[1]+T[2]-I*tau).bound()
    D=max((A.trace()-tau).norm() for A in T)
    eps=Q(L+2*D,3)
    rmax=1/alpha-2
    costerr=rmax*(S[0].bound(0)+S[1].bound(1))+S[2].pure().norm()
    ternerr=2*eps*(2*rmax+1)
    margin=2*z[-1]-costerr-ternerr
    print("first band, old lower gap in 1e-12 units:",margin*10**12//unit)
    assert margin<0
'''
exec(s,p.__dict__)
p.check("cert1.json.gz")
