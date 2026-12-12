"""Upper limit on each 9p and Chebyshev multipliers."""
from wide import *
import sdp
original=sdp.blocks1
def changed(name,axes_,co,poly,D,alpha,m,inc,types='TBSRLH'):
    b=float(os.getenv('CAP',3))
    if name in ['3x','s','xs','c']:
        assert co[0][0]==3
        co=[(b,co[0][1]),*co[1:]]
    yield from original(name,axes_,co,poly,D,alpha,m,inc,types)
sdp.blocks1=changed
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
