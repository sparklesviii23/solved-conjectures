"""Use the upper-eigenvalue complement in the three-label S blocks."""
import spherical, sdp, os, sys
from moment3 import F, G, I, P
U=F(os.environ.get("CAP",".75"))
assert F(1,2)<=U<=1
original=sdp.scatter
def sc(H,e,mode,i,j,alpha,m,inc):
    if mode=='S':
        q=H.c*2+sum((v*(G[b,a]-G[b,i]*G[i,a]) for (a,b),v in H.B.items()),P())
        H=I*(q*U)-H
    return original(H,e,mode,i,j,alpha,m,inc)
def setup():
    engine=spherical.setup()
    sdp.scatter=sc
    return engine
if __name__=="__main__":
    setup().fit(int(os.getenv('D4',4)),0,float(os.getenv("VIS",".79313")),.4,*map(int,sys.argv[1:4] or (10,8,6)))
