"""Exact flag and near-flag two-axis theorem. Pure standard library."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import sys,json,zipfile
here=Path(sys.argv[0]).resolve()
if not __debug__:raise RuntimeError('Assertions required')
if here.suffix!='.pyz':sys.path.insert(0,str(here.parent))
from fixed_verify import G,outer,tr,I,sc,sub,product
def roots(q):
    n=10**14;k=isqrt(q.numerator*n*n//q.denominator)
    l,u=F(k,n),F(k+1,n);assert l*l<=q<u*u
    return l,u
def theorem(mode=None):
    tau=F(1,12); b=F(13,250) if mode!='swap' else F(0)
    a=1-2*b
    c2=F(1,3)
    eps=F(1,60) if mode!='tilt' else F(1,40)
    # Closest nonzero Bloch point on an exposed plane, or origin in hull.
    # tr rho² = (1+|Bloch|²)/2.
    for n,r2 in [(3,F(1,9)),(4,F(0))]:
        assert (1+r2)/2<=c2+(1-c2)/n
    # In-plane polar pair's equal squared angular errors.
    L=(1-roots(1-c2)[0])/2;u=roots(c2)[1]
    assert b*(1+u)<tau
    assert a*L<F(247,3000) and b*(1+u)<F(247,3000) and b<F(247,3000)
    sl=L+(1-L)*eps*eps
    g=eps*(1+roots(sl)[1])
    assert tau>a*sl and tau>b and (tau-a*sl)*(tau-b)>a*b*g*g
    print('EXACT all conditioned flag + plane subsets at v >= 753/1000; full seven-ray rule at 3/4 for any near-flag triple with axial overlaps <=1/60 and projected squared overlap <=1/3',flush=True)
def inputs(mode=None):
    if here.suffix=='.pyz':
        with zipfile.ZipFile(here) as z:blob=z.read('fixed_flag_cases.json')
    else:blob=here.with_name('fixed_flag_cases.json').read_bytes()
    rows=json.loads(blob)
    for row in rows:
        rr=row['r'];v=[[G(F(x),F(y)) for x,y in zip(a,b)] for a,b in zip(*rr)]
        P0=[outer(vec) for vec in v];P=[sc(A,1/tr(A)) for A in P0]
        f,i,j=row['labels']
        if mode=='axis':i=f
        Q=sub(I,P[f]);A=P[i];B=P[j]
        x=tr(product(A,P[f]));y=tr(product(B,P[f]))
        assert 0<=x<=F(1,3600) and 0<=y<=F(1,3600)
        c2=tr(product(product(product(A,Q),B),Q))/((1-x)*(1-y))
        assert 0<=c2<=F(1,3)
    print('EXACT near-flag criterion on',len(rows),'saved configurations')
def main():
    if sys.argv[1:]==['--mutations']:
        import subprocess
        for mode in ('swap','tilt','axis'):
            p=subprocess.run([sys.executable,'-IS',str(here),mode],cwd='/tmp',capture_output=True,text=True)
            assert p.returncode!=0 and 'AssertionError' in p.stderr,mode
            print('REJECTED',mode)
        return
    assert len(sys.argv)<=2;mode=sys.argv[1] if len(sys.argv)>1 else None
    theorem(mode);inputs(mode)
if __name__=='__main__':main()
