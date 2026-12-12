"""Floating dual program with trace constraints, enriched pair powers and a current polygon."""
from joint import *
from master import Program,Grid
from polygon import polygon
class HEdges(Edges):
    def __init__(self,N,lo,v,D=2,extra=2,count=False):
        R=3/(1-v)-2
        pp=np.linspace(1/(3*N),1/3,N)
        ss=np.unique(np.r_[np.geomspace(lo,lo*R,N+1),1.])
        g=polygon(Grid(23,pp,ss,lo=lo,v=v))
        Program.__init__(self,g,1,D,extra,radius=200,count=count)
def run(D,v,lo,N,loops,pdeg=2,extra=0):
    P=Gram(D,[(lo,lo*(3/(1-v)-2))],pdeg,extra,(1-v)/3)
    P.cuts=[8/3*charge(1/9,1/9,1,1,np.array(.25),.375,pdeg,extra)]
    e=HEdges(N,lo,v,pdeg,extra,count='COUNT' in os.environ)
    best=-1e30;t0=now()
    for it in range(loops):
        t,u,x=P.solve(radius=float(os.getenv('RAD',100)))
        if u<1e-7:print('blocked',flush=True);break
        z,c,mx,k=e.cost(t)
        val=z[-1]-3*max(mx,0)
        print('it',it,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(z[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','trial'),t=t,u=u,x=x,cuts=P.cuts,v=v,lo=lo,D=D,margin=val,z=z,pdeg=pdeg,extra=extra,N=N)
        P.cuts.append(c)
        if u-val<1e-6 or val>float(os.getenv('TARGET',1e-4)):break
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),*map(int,sys.argv[4:]))
