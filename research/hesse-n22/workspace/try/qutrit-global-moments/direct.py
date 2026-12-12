"""Look for a global necessary upper half-plane on second moments."""
from quartic import *
import sdp,quartic
os.environ['Q']='2'
def newcols(x,y):
    # coeff t -> 6 * (J - x); h -> 6 * (B-y)
    yield [(UU,0,I),(U,0,I*(-x))]
    if y:yield [(UU,3,I),(ZERO,3,I*(-y))]
def direct(D,inc,alpha,m,a,b,c,k=0):
    for e in (U4,U3,U3V,U2V2):
        if e not in E:E.append(e)
    x=F(os.getenv('X','1'));y=F(os.getenv('Y','0'))
    assert inc or not y
    for j,f in enumerate(newcols(x,y)):yield ('moment',j),0,[writefields(fields(f))]
    yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
sdp.gram=direct
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
