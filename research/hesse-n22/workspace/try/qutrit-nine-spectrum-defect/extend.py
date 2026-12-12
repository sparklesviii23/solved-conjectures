"""Exact extension of a defect cutoff. Usage: extend.py path cap old new."""
from contextlib import redirect_stdout
from fractions import Fraction as Q
from io import StringIO
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import replay
if not __debug__:raise RuntimeError('Assertions required')
def extend(path,cap,old,cut):
    c=replay.read(path)
    h,d,sg,B,J,K=c['band']
    assert Q(c['v'])==Q(79313,100000) and Q(*c['cap'])==Q(cap)
    assert sg==1 and Q(h,d)==Q(old)
    for i in [3,4,5]:
        val=c['band'][i][0];c['band'][i][0]=-1
        try:replay.Proof(c).band()
        except AssertionError:print("rejected negative pivot",i-3)
        else:raise ValueError(i)
        c['band'][i][0]=val
    p=replay.Proof(c);R=p.ratio
    with redirect_stdout(StringIO()):net=p.run()
    print("original margin",net)
    [g,x,y]=B;[j]=J;[k]=K
    lo=Q(33,50)
    assert (1-lo/2)**2>(lo/2)**2*(R+1)**2/(4*R)
    assert g>0
    M=(g*(3+6*R)/9+2*x+j+3*k+(lo if y<k else 3)*(y-k))/c['scale']
    print("upper bound on normalized mark",M)
    a=Q(cut)
    cost=(Q(h,d)-a)*729*M
    print("charge",cost,"new margin",net-cost)
    assert M>0 and cost>0 and net>cost
    print("visibility",p.v,"cap",p.cap,"defect >=",a)
    print("PASS")
if __name__=="__main__":extend(*sys.argv[1:])
