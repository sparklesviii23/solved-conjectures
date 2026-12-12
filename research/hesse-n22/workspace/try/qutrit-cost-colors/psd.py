"""Outer approximation of positive correlation kernels on the pair grid."""
from normal import *
from scipy.special import eval_jacobi
class Positive(Program):
    def __init__(self,*args):
        super().__init__(*args)
        self.old=self.l
        self.niters=0
        self.col=[]
        self.freq=int(os.getenv("FREQ",3))
        self.vectors=[]
        self.M,k=self.m,self.d
        self.cols=[]
    def addtrips(self,data,tags):
        if len(data):
            A=sparse.hstack([sparse.csr_matrix(np.stack(data)),sparse.csr_matrix((len(data),self.l-self.m))])
            add(self.a,A)
            self.tags.extend(tags)
    def extend(self,vec,k):
        g=self.g;m=self.m;n=g.n
        self.col.append((vec,k))
        # pair kernel times 1.5; row reduces score through -1.5*p f_i^2
        y=np.zeros(len(self.tags))
        y[:n]=1.5*g.p*vec**2
        for row,tag in enumerate(self.tags):
            if tag[0]=='pair':
                _,h,r,x=tag
                y[row]=vec[g.i[r]]*vec[g.j[r]]*eval_jacobi(k,1,0,2*g.x[r,x]-1)/(k+1)
        w=np.flatnonzero(y)
        self.a.addCol(0.,0.,1.,len(w),w.astype(np.int32),y[w])
        self.l+=1
    def neg(self):
        y=-np.array(self.a.getSolution().row_dual)
        g=self.g;n=g.n
        inds=np.array([(tag[2],tag[3],w/3) for tag,w in zip(self.tags,y) if tag[0]=='pair' and w>1e-10])
        if not len(inds):return []
        b,k=inds[:,:2].astype(int).T
        w=inds[:,2]
        cuts=[]
        for i in range(self.freq+1):
            u=np.diag(g.p*y[:n])
            z=eval_jacobi(i,1,0,2*g.x[b,k]-1)/(i+1)
            np.add.at(u,(g.i[b],g.j[b]),w*z)
            np.add.at(u,(g.j[b],g.i[b]),w*z)
            val,v=np.linalg.eigh(u)
            # up to 2 cuts per parameter
            for t in range(int(os.getenv('NUM',2))):
                cuts.append((val[t],v[:,t],i))
        return sorted(cuts,key=lambda v:v[0])
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.d;l=self.l
        A,B,C,D,R,lam=Z[m:self.old-4].reshape(-1,6).T
        W=Z[:m].reshape(-1,d)
        H=Z[self.old-4];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        def dot(t,w):
            return np.einsum('ijk,ik->ij',t,W[w])
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a=a-dot(f0,self.ij)-dot(h0,self.ji)-.5*g.al*(1-g.x)*(lam[i,None]*t+lam[j,None]*s)
        b=C[i,None]-dot(f1,self.ij);c=C[j,None]-dot(h1,self.ji)
        if self.col:
            coords=np.stack([vec for vec,k in self.col])
            freq=np.array([k for vec,k in self.col])
            for degree in np.unique(freq):
                ix=freq==degree
                kernel=eval_jacobi(degree,1,0,2*g.x-1)/(degree+1)
                u=(coords[ix].T*Z[self.old:][ix])@coords[ix]
                a+=u[i,j,None]*kernel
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
        E[:,self.old-4]=cost
        if self.col:
            E[:,self.old:]=(coords[:,i[bad]]*coords[:,j[bad]]*eval_jacobi(freq[:,None],1,0,2*x-1)/(freq[:,None]+1)).T
        add(self.a,E)
        for h1_,r1_,k1_ in zip(h,bad,k):
            self.fixed.add((int(h1_),int(r1_),int(k1_)))
            self.tags.append(('pair',h1_,r1_,k1_))
        return v.max(),len(bad)
    def solve(self):
        for it in range(60):
            self.a.run()
            assert self.a.getModelStatus()==hi.HighsModelStatus.kOptimal,self.a.getModelStatus()
            z=np.array(self.a.getSolution().col_value)
            if z[self.old-1]<1e-7 and self.fixed:return z,0
            mx,k=self.paircuts(z)
            if not k:return z,mx
        raise RuntimeError('incomplete')
def run(lo,N,loops):
    D=2;extra=2;t0=clock()
    g=Grid(13,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,10,N+1),1]),lo=lo)
    a=Positive(g,1,D,extra)
    pool=collect(0,g.al,D,extra,403)
    print('one type',D,extra,lo,N,len(pool),len(g.s),len(g.i),flush=True)
    F=np.array([v[2].sum(0) for v in pool])
    a.addtrips([f@v[3] for f,v in zip(F,pool)],[('init',i) for i in range(len(pool))])
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m];u=Z[a.old-1];ev=a.neg()
        print(it,'margin %.7g gap %.3g rows %d time %.2f cols %d'%(u,mx,len(a.tags),clock()-t0,len(a.col)),end=' ',flush=True)
        if ev:
            print('negative',np.round([b for b,c,d in ev[:3]],6),end=' ',flush=True)
        if u<1e-7:
            if not ev or ev[0][0]>-1e-6:
                print('blocked',flush=True);break
            for b,c,d in ev:
                if b<-5e-7:a.extend(c,d)
            print('strengthen',flush=True)
            continue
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
if __name__=='__main__':run(float(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
