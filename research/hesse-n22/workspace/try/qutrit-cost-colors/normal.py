from kernel import *
import highspy as hi
from scipy import sparse
from time import perf_counter as clock
def add(A,mat,b=0):
    m=sparse.csr_matrix(mat)
    if m.shape[0]==0:return
    A.addRows(m.shape[0],np.full(m.shape[0],-hi.kHighsInf),np.broadcast_to(float(b),(m.shape[0],)).copy(),m.nnz,m.indptr,m.indices,m.data)
class Program:
    def __init__(self,g,K,D=2,extra=2,radius=1,count=True):
        self.g,self.K,self.D,self.extra=g,K,D,extra
        self.d=d=9*(D+1)+2*(D+2)+extra
        n=g.n
        self.m=m=d*K*K
        self.l=l=m+6*n+4
        self.a=a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-radius,radius)]*m+([(-50,50)]*4+[(-20,20 if count else 0),(0,50)])*n+[(0,50),(-50,0),(-50,50),(-50,50)]).T.copy()
        if not count:lo[m+4:-4:6]=0
        a.addCols(l,obj,lo,up,0,[],[],[])
        y=np.zeros((n,l));r=np.arange(n)
        y[r[:,None],m+6*r[:,None]+np.arange(6)[None]]=np.stack([-3*(1-g.p),-3*(1/3-g.p),np.full(n,-1.),-3*(1-g.p*g.s),-3*(8/9-1+g.p),-(g.al*g.s-(.5-g.al)*g.hi)],axis=1)
        y[:,-4:]=np.stack([np.full(n,g.v*g.hi/3-2*g.al),1/g.p-9,g.s-1,np.ones(n)],axis=1)
        add(a,y)
        self.nrow=n;self.tags=[('node',i) for i in range(n)]
        self.fixed=set()
        c=g.colors
        self.ij=c[g.i]*K+c[g.j];self.ji=c[g.j]*K+c[g.i]
        # conditional assignment to an independent normal report, beta=3q x
        y=g.y;z=g.z;x=g.x;s=g.s[g.i,None];t=g.s[g.j,None]
        self.addi=x*np.maximum(t*z-(1-2*g.al)*(t-g.lo),0)
        self.addj=x*np.maximum(s*y-(1-2*g.al)*(s-g.lo),0)
        self.pairdata=[]
        for i,j in [(g.i,g.j),(g.j,g.i)]:
            p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
            f0=charge(p,q,s,t,g.x,0,D,extra)
            f1=charge(p,q,s,t,g.x,1,D,extra)-f0
            self.pairdata.append((f0,f1))
    def addtrips(self,data,tags):
        if len(data):
            A=sparse.hstack([sparse.csr_matrix(np.stack(data)),sparse.csr_matrix((len(data),self.l-self.m))])
            add(self.a,A)
            self.tags.extend(tags)
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.d;l=self.l
        A,B,C,D,R,lam=Z[m:-4].reshape(-1,6).T
        W=Z[:m].reshape(-1,d)
        H=Z[-4];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        def dot(t,w):
            return np.einsum('ijk,ik->ij',t,W[w])
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a=a-dot(f0,self.ij)-dot(h0,self.ji)-.5*g.al*(1-g.x)*(lam[i,None]*t+lam[j,None]*s)
        b=C[i,None]-dot(f1,self.ij);c=C[j,None]-dot(h1,self.ji)
        viol=a+b*g.y+c*g.z+(H+.5*(lam[i]+lam[j])[:,None])*g.Q
        viol-=.5*(lam[i,None]*self.addi+lam[j,None]*self.addj)
        v=viol.reshape(-1,len(i),g.x.shape[1]).transpose(1,0,2).reshape(len(i),-1)
        w=v.argmax(1);bad=np.flatnonzero(v.max(1)>1e-7)
        if not self.fixed:bad=np.arange(len(i))
        if not len(bad):return v.max(),0
        h,k=np.unravel_index(w[bad],(len(g.y),g.x.shape[1]))
        mask=np.array([(int(u),int(b),int(d0)) not in self.fixed for u,b,d0 in zip(h,bad,k)])
        h,k,bad=h[mask],k[mask],bad[mask]
        if not len(bad):return v.max(),0
        idx=(h,bad,k);x=g.x[bad,k];y=g.y[idx];z=g.z[idx];cost=g.Q[idx]
        E=np.zeros((len(bad),l));r=np.arange(len(bad))[:,None]
        for nodes,other,yy,orientation,v0,v1 in [(i,j,y,self.ij,f0,f1),(j,i,z,self.ji,h0,h1)]:
            first,second=nodes[bad],other[bad]
            E[r,m+6*first[:,None]+np.arange(6)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,.5*(cost-g.al*(1-x)*g.s[second])],axis=1)
            E[r,d*orientation[bad,None]+np.arange(d)]-=v0[bad,k]+v1[bad,k]*yy[:,None]
        E[r.ravel(),m+6*i[bad]+5]-=.5*self.addi[idx]
        E[r.ravel(),m+6*j[bad]+5]-=.5*self.addj[idx]
        E[:,-4]=cost;add(self.a,E)
        for h1_,r1_,k1_ in zip(h,bad,k):
            self.fixed.add((int(h1_),int(r1_),int(k1_)))
            self.tags.append(('pair',h1_,r1_,k1_))
        return v.max(),len(bad)
    def solve(self):
        for it in range(60):
            self.a.run()
            assert self.a.getModelStatus()==hi.HighsModelStatus.kOptimal,self.a.getModelStatus()
            z=np.array(self.a.getSolution().col_value)
            if z[-1]<1e-7 and self.fixed:return z,0
            mx,k=self.paircuts(z)
            if not k:return z,mx
        raise RuntimeError('incomplete')
    def support(self):
        y=-np.array(self.a.getSolution().row_dual)
        return [(self.tags[i],y[i]) for i in np.argsort(-y) if y[i]>1e-7]
def single(D,extra,lo,N,loops,nr=0):
    t0=clock()
    R=10
    s=lo*np.geomspace(1,R,N+1)
    if os.getenv('IDENT'):s=np.array([1.])
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[s,1]),lo=lo)
    a=Program(g,1,D,extra)
    pool=collect(nr,g.al,D,extra,403)
    print('one type',D,extra,lo,N,len(pool),len(g.s),len(g.i),flush=True)
    F=np.array([v[2].sum(0) for v in pool])
    a.addtrips([f@v[3] for f,v in zip(F,pool)],[('init',i) for i in range(len(pool))])
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:
            print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(_,so,_,_) in enumerate(pool):
            so.update(q=np.r_[-z@F[i],np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F[i]@r.x[:12]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
    if os.getenv('SAVE'):
        np.savez(os.getenv('SAVE'),Z=Z)
        for tag,w in a.support()[:18]:
            if tag[0]=='pair':
                _,h,b,k=tag;i,j=g.i[b],g.j[b]
                print('e',round(float(w),6), np.round([g.p[i],g.p[j],g.s[i],g.s[j],g.x[b,k],g.y[h,b,k],g.z[h,b,k]],5))
            elif tag[0]=='node':
                i=tag[1];print('node',round(float(w),6),g.p[i],g.s[i])
            else:print(tag,round(float(w),6))
if __name__=='__main__':single(*map(int,sys.argv[1:3]),float(sys.argv[3]),*map(int,sys.argv[4:]))
