"""Standard library replay. Additional scalar terms against the mean trace."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-weight-four')]
from verify4 import *
import moment3
def generate_extra(D,inc):
    assert inc==1
    n=9*(D+1)+2*(D+2)
    g=list(moment3.generate(D,0))[:n]
    for e in [ZERO,U,V,UV,UU,(0,2,0),UUV,(1,2,0)]:
        for i,terms in enumerate(g):
            if i<9*(D+1) and i%9>=3:continue
            if i>=9*(D+1) and (i-9*(D+1))%2:continue
            assert all(not H.B and t==0 for w,t,H in terms)
            yield [(add(w,e),3,H) for w,t,H in terms]
    yield from generate4(D,inc)
verify3.generate=generate_extra
if __name__=='__main__':check3(load(sys.argv[1]))
