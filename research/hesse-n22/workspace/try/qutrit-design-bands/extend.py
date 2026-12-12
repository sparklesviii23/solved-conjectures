"""Verify the wider outer band and test mutations of all new Gram blocks."""
import sys
from pathlib import Path
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
import replay
from fractions import Fraction as Q
from contextlib import redirect_stdout
from io import StringIO
if not __debug__:raise RuntimeError('Assertions required')
def test():
    c=replay.read(src/'far-v.gz')
    assert Q(c['v'])==Q(191,250)
    h,d,s,B,J,K=c['band'];assert Q(h,d)==Q(31,500) and s==1
    for i in [3,4,5]:
        old=c['band'][i][0];c['band'][i][0]=-1
        try:replay.Proof(c).band()
        except AssertionError:print("rejected bad pivot",i-3)
        else:raise ValueError(i)
        c['band'][i][0]=old
    p=replay.Proof(c);R=p.ratio
    with redirect_stdout(StringIO()):net=p.run()
    print("original margin",net)
    [g,x,y]=B;[j]=J;[k]=K
    lo=Q(7,10)
    assert (1-lo/2)**2>(lo/2)**2*(R+1)**2/(4*R)
    assert g>0 and y-k<0
    M=(g*(3+6*R)/9+2*x+j+3*k+lo*(y-k))/c['scale']
    print("upper bound on normalized mark",M)
    a=Q(153,2500)
    cost=(Q(h,d)-a)*729*M
    print("charge",cost,"new margin",net-cost)
    assert M>0 and cost>0 and net>cost
    print("visibility",p.v,"defect >=",a)
    print("PASS")
if __name__=="__main__":test()
