from joint import *
from master import Program,Grid
class Ratio(Edges):
    def __init__(self,N,r,ns=1,D=2,extra=2,sc=1):
        pp=np.linspace(1/(3*N),1/3,N)
        ss=np.unique(np.r_[np.geomspace(sc,sc*r,ns+1),1.])
        g=Grid(25,pp,ss,lo=sc,hi=min(1.,sc*r))
        Program.__init__(self,g,1,D,extra,radius=100,count=False)
def search(D,N,R,base,NS,loops):
    P=Gram(D,[(base,base*R)])
    P.add_hesse()
    e=Ratio(N,R,NS,sc=base)
    best=-1e30;t0=now()
    for it in range(loops):
        t,u,x=P.solve()
        if u<1e-7:print('blocked',flush=True);break
        z,c,mx,k=e.cost(t)
        val=z[-1]-3*mx
        print('it',it,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(z[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','trial'),t=t,u=u,x=x,cuts=P.cuts,R=R,base=base,D=D,margin=val,z=z)
        P.cuts.append(c)
        if u-val<1e-6 or val>1e-4:break
if __name__=='__main__':search(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]),int(sys.argv[5]),int(sys.argv[6]))
