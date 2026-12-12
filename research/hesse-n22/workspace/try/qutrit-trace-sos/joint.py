from conecheck import *
from edges import Edges,charge
from itertools import combinations_with_replacement
class Gram:
    def __init__(self,D,limits,pdeg=2,extra=2,alpha=1/12):
        t0=now()
        self.limits=limits
        K=len(limits);self.K=K
        dt=9*(pdeg+1)+2*(pdeg+2)+extra
        self.d=d=dt*K*K
        self.dt=dt
        self.cols=[]
        self.sizes=[]
        self.cones=[]
        E=[];G=[];traces=[];self.sc=[];full=[]
        for c in combinations_with_replacement(range(K),3):
            M,t,s,keys,r,sc,tr,ind=data(c,D,limits,pdeg,extra,alpha)
            P=sparse.csr_matrix((np.ones(len(ind)),(np.arange(len(ind)),ind)),shape=(len(ind),d+1))
            C=(M[:,:len(ind)]@P).tocsr()
            B=(M[:,len(ind):]@sparse.diags(sc)).tocsr()
            E.append(C[r]);G.append(B[r])
            traces.append(tr);self.sc.append(sc)
            self.cones.extend(cones(s))
            full.append((C,B));self.sizes.append(len(sc));self.cols.append((c,keys,s))
        self.sc=np.concatenate(self.sc)
        self.trace=np.concatenate(traces)
        self.A=sparse.hstack([sparse.vstack(E),sparse.block_diag(G)]).tocsc()
        self.full=full
        self.n=self.A.shape[1];m=len(self.sc)
        self.B=sparse.hstack([sparse.csr_matrix((m,d+1)),-sparse.eye(m)]).tocsc()
        self.cuts=[]
        print('assembled',self.A.shape,'time',now()-t0,flush=True)
    def solve(self,radius=100):
        t0=now()
        m,d,k=self.n,self.d,len(self.cuts)
        obj=np.zeros(m);obj[d]=-1
        C=sparse.hstack([-sparse.csr_matrix(self.cuts),np.ones((k,1)),sparse.csr_matrix((k,m-d-1))])
        tr=np.r_[np.zeros(d+1),self.trace]
        A=sparse.vstack([self.A,tr[None],C,self.B]).tocsc()
        b=np.r_[np.zeros(self.A.shape[0]),radius,np.zeros(k+m-d-1)]
        opt=options()
        so=cl.DefaultSolver(sparse.csc_matrix((m,m)),obj,A,b,[cl.ZeroConeT(self.A.shape[0]),cl.NonnegativeConeT(k+1)]+self.cones,opt)
        r=so.solve()
        x=np.array(r.x)
        errs=[];a=d+1
        for C,B in self.full:
            l=B.shape[1];errs.append(max(abs(C@x[:d+1]+B@x[a:a+l])));a+=l
        print(str(r.status),r.iterations,'upper %.7g err %.3g trace %.4g time %.3g'%(x[d],max(errs),tr@x,now()-t0),end=' ',flush=True)
        return x[:d],x[d],x[d+1:]*self.sc
    def add_hesse(self,s=1.):
        x=np.array(.25)
        y=.5*(1-x)
        a=np.searchsorted([r[1] for r in self.limits],s)
        c=np.zeros(self.d)
        j=self.dt*(a*self.K+a)
        c[j:j+self.dt]=8/3*charge(1/9,1/9,s,s,x,y)
        self.cuts.append(c)
def run(D,lo,N,loops,pivots):
    limits=list(zip([lo]+pivots,pivots+[10*lo]))
    P=Gram(D,limits)
    P.add_hesse()
    e=Edges(N,pivots,lo,tight=int(os.getenv("TIGHT",0)),count='NO' not in os.environ)
    best=-1e30;t0=now()
    for it in range(loops):
        t,u,x=P.solve()
        if u<1e-7:print('blocked',flush=True);break
        z,c,mx,k=e.cost(t)
        val=z[-1]-3*mx
        print('it',it,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(z[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','trial'),t=t,u=u,x=x,cuts=P.cuts,limits=limits,D=D,margin=val)
        P.cuts.append(c)
        if u-val<1e-6 or val>1e-4:break
if __name__=='__main__':run(int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),list(map(float,sys.argv[5:])))
