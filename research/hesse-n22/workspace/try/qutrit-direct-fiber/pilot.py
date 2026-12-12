from experiment import *
from master import Program,Grid,add,hi,clock
from fiber import poly,maximum
from cone import make
from kernel import grid,features
class New(Program):
    def __init__(self,g,K,D=2,extra=2,radius=1,count=True):
        self.g,self.K,self.D,self.extra=g,K,D,extra
        self.d=d=9*(D+1)+2*(D+2)+extra
        n=g.n
        self.m=m=d*K*K
        self.l=l=m+7*n+4
        self.a=a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-radius,radius)]*m+([(-50,50)]*4+[(-20,20 if count else 0),(0,50),(0,50)])*n+[(0,50),(-50,0),(-50,50),(-50,50)]).T.copy()
        if not count:lo[m+4:-4:7]=0
        if os.getenv('NOPLANT'):up[m+6:-4:7]=0.
        a.addCols(l,obj,lo,up,0,[],[],[])
        y=np.zeros((n,l));r=np.arange(n)
        y[r[:,None],m+7*r[:,None]+np.arange(7)[None]]=np.stack([-3*(1-g.p),-3*(1/3-g.p),np.full(n,-1.),-3*(1-g.p*g.s),-3*(8/9-1+g.p),-(g.al*g.s-(.5-g.al)*g.hi),-g.al*g.s],axis=1)
        y[:,-4:]=np.stack([np.full(n,g.v*g.hi/3-2*g.al),1/g.p-9,g.s-1,np.ones(n)],axis=1)
        add(a,y)
        self.nrow=n;self.tags=[('node',i) for i in range(n)]
        self.fixed=set()
        c=g.colors
        self.ij=c[g.i]*K+c[g.j];self.ji=c[g.j]*K+c[g.i]
        self.pairdata=[]
        for i,j in [(g.i,g.j),(g.j,g.i)]:
            p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
            f0=charge(p,q,s,t,g.x,0,D,extra)
            f1=charge(p,q,s,t,g.x,1,D,extra)-f0
            self.pairdata.append((f0,f1))
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.d;l=self.l
        A,B,C,D,R,lam,plant=Z[m:-4].reshape(-1,7).T
        W=Z[:m].reshape(-1,d)
        H=Z[-4];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        def dot(t,w):
            return np.einsum('ijk,ik->ij',t,W[w])
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a=a-dot(f0,self.ij)-dot(h0,self.ji)-.5*g.al*(1-g.x)*(lam[i,None]*t+lam[j,None]*s)
        beta=(1-.81649)/2
        a-=(g.al-beta)*(1-g.x)*(plant[i,None]*t+plant[j,None]*s)
        slope=beta-(1-beta)*g.x
        b=C[i,None]-dot(f1,self.ij)-slope*s*plant[j,None]
        c=C[j,None]-dot(h1,self.ji)-slope*t*plant[i,None]
        w=(H+.5*(lam[i]+lam[j])[:,None])
        v,Y,Z0,Q=maximum(g,a,b,c,w)
        bad=np.flatnonzero(v.max(1)>2e-7)
        if not self.fixed:bad=np.flatnonzero(g.valid.any(1))
        if not len(bad):return v.max(),0
        k=v[bad].argmax(1);idx=bad,k
        x,y,z,cost=g.x[idx],Y[idx],Z0[idx],Q[idx]
        E=np.zeros((len(bad),l));r=np.arange(len(bad))[:,None]
        for nodes,other,yy,zz,orientation,v0,v1 in [(i,j,y,z,self.ij,f0,f1),(j,i,z,y,self.ji,h0,h1)]:
            first,second=nodes[bad],other[bad]
            pl=g.s[second]*((g.al-beta)*(1-x)+(beta-(1-beta)*x)*zz)
            E[r,m+7*first[:,None]+np.arange(7)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,.5*(cost-g.al*(1-x)*g.s[second]),-pl],axis=1)
            E[r,d*orientation[bad,None]+np.arange(d)]-=v0[bad,k]+v1[bad,k]*yy[:,None]
        E[:,-4]=cost;add(self.a,E)
        self.fixed.add(1)
        for h1_,r1_,k1_ in zip(y,bad,k):self.tags.append(('pair',h1_,r1_,k1_))
        return v.max(),len(bad)
def trial(v,lo,N,cycles=8,D=2,extra=2,rays=-1):
    t0=clock();R=1/((1-v)/3)-2
    g=poly(Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,R,N+1),1]),lo=lo,v=v))
    a=New(g,1,D,extra,count='NOCNT' not in os.environ)
    pool=[];rng=np.random.default_rng(42)
    for r in grid(rng,0):
        so,b=make(r,alpha=g.al)
        w=so.solve()
        if 'Solved' not in str(w.status):continue
        f=features(r,b,D,extra).sum(0)
        pool.append((so,f,w.x[:12]))
    a.addtrips([f@t for _,f,t in pool],[('init',i) for i in range(len(pool))])
    print('one type',v,lo,N,len(pool),g.n,len(g.i),flush=True)
    for it in range(cycles):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,_) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F@r.x[:12]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
if __name__=='__main__':trial(float(sys.argv[1]),float(sys.argv[2]),*map(int,sys.argv[3:]))
