"""Generate certificates for narrow trace ratios, arbitrary weights. Float search only."""
from joint import *
from master import add,hi,charge
def bern(d):
    from math import comb
    t=np.linspace(0,1,d+1)
    return np.linalg.inv(np.stack([comb(d,i)*t**i*(1-t)**(d-i) for i in range(d+1)],axis=1))
def cells(R,N):
    c=(10-1/R)/12
    j=(10*R-1)/12
    d=c*c/(c+j)
    h=(1-c)/(1-d)
    return [(a+(b-a)*l/N,a+(b-a)*(l+1)/N,k,u) for a,b,k,u in ((0,h,c,d),(h,1,1,1)) for l in range(N)]
class Oracle:
    def __init__(self,R,N,K=5,pdeg=2,cap=True):
        self.N=N;self.K=K;self.pdeg=pdeg
        self.d=d=9*(pdeg+1)+2*(pdeg+2)
        r=np.array([1,R] if R>1 else [1])
        self.P=np.tile(np.linspace(0,1/3,N+1),len(r));self.S=np.repeat(r,N+1)
        n=self.n=len(self.P)
        l=self.l=d+3*n+2
        a=self.a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-200.,200.)]*(l-2)+[(-200.,0.),(-200.,200.)]).T.copy()
        a.addCols(l,obj,lo,up,0,[],[],[])
        A=[]
        t=np.linspace(0,1,4)
        B=bern(3)
        for ix,p in enumerate(self.P):
            if ix%(N+1)==N:continue
            u=p+t/(3*N)
            w=np.stack([3*u*(1-u),3*u*(1/3-u),u],axis=1)
            M=np.zeros((4,l))
            M[:,d+3*ix:d+3*ix+6]=np.hstack([-w*(1-t[:,None]),-w*t[:,None]])
            M[:,-2]=1-9*u;M[:,-1]=u
            A.append(B@M)
        add(a,np.vstack(A))
        self.i,self.j=np.triu_indices(n)
        self.fixed=set()
        c=self.P[self.i]-1/(3*N)
        h=self.P[self.j]-1/(3*N)
        self.xmax=np.where((c>0)&(h>0),np.minimum(1,np.maximum(0,(1-3*c)*(1-3*h))/np.maximum(9*c*h,1e-25)),1.) if cap else np.ones(len(c))
        a=np.array(cells(R,K))
        self.sel=a[:,0][None,:]<=self.xmax[:,None]+1e-10
        b=np.maximum(a[:,0],np.minimum(a[:,1],self.xmax[:,None]))
        deg=pdeg+2
        self.B=bern(deg)
        self.x=X=a[None,:,0,None]+(b-a[:,0])[:,:,None]*np.linspace(0,1,deg+1)
        self.y=Y=a[None,:,2,None]-a[None,:,3,None]*X
        self.bx=X@self.B.T;self.by=Y@self.B.T
        self.pairdata=[]
        for i,j in [(self.i,self.j),(self.j,self.i)]:
            p,q,s,t=[r[:,None,None] for r in (self.P[i],self.P[j],self.S[i],self.S[j])]
            f0=charge(p,q,s,t,X,0,pdeg,0)
            f1=charge(p,q,s,t,X,Y,pdeg,0)-f0
            self.pairdata.append((np.einsum('ak,mnkd->mnad',self.B,f0),np.einsum('ak,mnkd->mnad',self.B,f1)))
    def sep(self,x):
        d=self.d;l=self.l
        A,B,C=x[d:-2].reshape(-1,3).T
        W=x[:d];i,j=self.i,self.j
        (f0,f1),(g0,g1)=self.pairdata
        a=(A[i]+A[j])[:,None,None]+(B[i]+B[j])[:,None,None]*self.bx-(f0@W+g0@W)
        b=C[i,None,None]*self.by-f1@W
        c=C[j,None,None]*self.by-g1@W
        q=a+np.maximum(b,0)+np.maximum(c,0)
        q[~self.sel]=-1.e30
        v=q.reshape(len(i),-1)
        w=v.argmax(1);bad=np.flatnonzero(v.max(1)>1e-7)
        if not self.fixed:bad=np.arange(len(i))
        if not len(bad):return v.max(),0
        h,k=np.unravel_index(w[bad],q.shape[1:]);idx=(bad,h,k)
        yy,zz=b[idx]>0,c[idx]>0
        xx=self.bx[idx];Y=self.by[idx]
        E=np.zeros((len(bad),l));r=np.arange(len(bad))[:,None]
        for first,act,k0,k1 in [(i[bad],yy,f0,f1),(j[bad],zz,g0,g1)]:
            E[r,d+3*first[:,None]+np.arange(3)]+=np.stack([np.ones_like(xx),xx,act*Y],axis=1)
            E[:,:d]-=k0[idx]+k1[idx]*act[:,None]
        add(self.a,E)
        self.fixed.add(len(self.fixed))
        return v.max(),len(bad)
    def cost(self,t):
        a=self.a;a.changeColsBounds(self.d,np.arange(self.d,dtype=np.int32),t,t)
        for k in range(120):
            a.run()
            assert a.getModelStatus()==hi.HighsModelStatus.kOptimal,a.getModelStatus()
            sol=a.getSolution()
            x=np.array(sol.col_value)
            v,b=self.sep(x)
            if not b:
                c=-np.array(sol.col_dual[:self.d])
                return x,c,v,k
        raise RuntimeError('too many')
def search(D,N,R,K,loops):
    P=Gram(D,[(1,R)],extra=0)
    P.cuts=[8/3*charge(1/9,1/9,1,1,np.array(.25),.375,2,0)]
    e=Oracle(R,N,K,cap=not os.getenv('UNCAP'))
    best=-1e30;t0=now()
    for it in range(loops):
        t,u,x=P.solve()
        if u<1e-7:print('blocked',flush=True);break
        z,c,mx,k=e.cost(t)
        val=z[-1]-3*max(mx,0)
        print('it',it,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(z[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','trial'),t=t,u=u,x=x,cuts=P.cuts,R=R,N=N,K=K,D=D,margin=val,z=z)
        P.cuts.append(c)
        if u-val<1e-6 or val>float(os.getenv('TARGET',1e-4)):break
if __name__=='__main__':search(int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]))
