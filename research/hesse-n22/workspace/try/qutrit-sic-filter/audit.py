"""Independent check of all noisy majorants by endpoint and vertex values."""
from fractions import Fraction as F
from pathlib import Path
from itertools import permutations
import sys
if not __debug__:raise RuntimeError('Assertions required')
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from vertices import upperok
def check(y,b):
    v=F(793129,1000000);a=(1-v)/3
    if not min(b)>a*max(y):return False
    for i,j,c in permutations(range(3)):
        u=b[i]-b[j];d=b[j]
        h=v*(y[i]-y[j]);k=v*y[j]+a*(y[i]+y[j])
        x=u*(u-h);z=d*(d-k)+a*(v+a)*y[i]*y[j];w=2*u*d-h*d-u*k
        for p in ([0,1,-w/(2*x)] if x>0 else [0,1]):
            if 0<=p<=1:
                if 2*(d+u*p)<h*p+k or x*p*p+w*p+z<0:return False
    return True
if __name__=='__main__':
    size=int(sys.argv[1]) if len(sys.argv)>1 else 64
    seen=set()
    for line in (here/('mesh%d.txt'%size)).read_text().splitlines():
        i,j,*nums=map(int,line.split())
        assert (i,j) not in seen;seen.add((i,j))
        t=F(min(4*i*i,size*i),size**2)
        y=[1,t,t*F(j,size)]
        b=[F(x,10**11) for x in nums]
        assert check(y,b)
        under=[v*F(999,1000) for v in b]
        assert not check(y,under) and not upperok(y,under)
    assert seen=={(i,j) for i in range(size+1) for j in range(size+1)}
    print('covered',len(seen),'nodes with the independent edge test')
    print('rejected',len(seen),'majorants reduced by a factor 999/1000 in both checkers')
    print('PASS')
