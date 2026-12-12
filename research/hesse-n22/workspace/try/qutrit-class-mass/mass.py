"""Fixed class masses and moments at 3/4. Numerical exchange."""
from master import *
from cone import make
from polygon import polygon
import itertools
def grid0(m,N,b,r,t,n,nx=16,sub=1):
    # r=mass low, t=weighted low traces, n=count low. Include split boundary twice.
    s=np.unique(np.r_[m*np.geomspace(1,10,N+1),1,b,b+1.e-10])
    pp=np.linspace(1/(3*N),1/3,N)
    g=Grid(nx,pp,s,m,tag=lambda p,s:(s>b).astype(int))
    c=g.colors
    l=np.array([m,b]);h=np.array([b,10*m])
    rr=np.array([r,1-r]);tt=np.array([t,1-t]);nn=np.array([n,9-n])
    assert np.all(rr*l<=tt+1e-8) and np.all(rr*h>=tt-1e-8)
    def keep(p,s,c):
        f=np.arange(2)[:,None,None]==c[None]
        w=rr[:,None]-(f*p).sum(1)
        v=tt[:,None]-(f*p*s).sum(1)
        k=nn[:,None]-f.sum(1)
        return np.all((w>=-1e-8)&(w<=k/3+1e-8)&(k>=0)&(v>=w*l[:,None]-1e-8)&(v<=w*h[:,None]+1.e-8),0)
    if not os.getenv('PRUNE'):
        def keep(p,s,c):return np.ones((p.shape[1],),bool)
    good=keep(g.p[None],g.s[None],c[None])
    z=np.stack([g.i,g.j]);sel=good[g.i]&good[g.j]&keep(g.p[z],g.s[z],c[z])
    g.i=(np.cumsum(good)-1)[g.i[sel]];g.j=(np.cumsum(good)-1)[g.j[sel]]
    g.p=g.p[good];g.s=g.s[good];g.colors=c[good]
    g.n=len(g.p);g.w=len(g.i)
    g.x=g.x[sel]
    return polygon(g)
class Moment(Program):
    def __init__(self,g,r,t,n0,D=2,extra=2,radius=1,color=True,count=True):
        self.g,self.K,self.D,self.extra=g,2 if color else 1,D,extra
        self.d=d=9*(D+1)+2*(D+2)+extra
        n=g.n;K=self.K
        self.w=w=d+2*(D+2)+extra if K>1 else d
        self.m=m=w*K*K
        self.l=l=m+9*n+7
        self.a=a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-radius,radius)]*m+([(-50,50)]*8+[(0,50)])*n+[(0,50),(-50,0),(-50,50),(-50,50),(-50,50),(-50,50),(-50,50)]).T.copy()
        if os.getenv('RELAX') or not count:
            for h in ((4,7) if not count else (7,)):lo[m+h:-7:9]=0;up[m+h:-7:9]=0
        if os.getenv('FREE'):lo[-2]=up[-2]=0
        a.addCols(l,obj,lo,up,0,[],[],[])
        y=np.zeros((n,l));ix=np.arange(n)
        L=1-g.colors
        y[ix[:,None],m+9*ix[:,None]+np.arange(9)[None]]=np.stack([-3*(1-g.p),-3*(1/3-g.p),np.full(n,-1.),-3*(1-g.p*g.s),-3*(8/9-1+g.p),-3*(r-g.p*L),-3*(t-g.p*g.s*L),-3*((n0-L)/9-r+g.p*L),-(g.al*g.s-(.5-g.al)*g.hi)],axis=1)
        y[:,-7:]=np.stack([np.full(n,g.v*g.hi/3-2*g.al),1/g.p-9,g.s-1,L-r,L*g.s-t,L/g.p-n0,np.ones(n)],axis=1)
        add(a,y)
        self.nrow=n;self.tags=[('node',i) for i in range(n)]
        self.fixed=set()
        c=g.colors if color else np.zeros(n,int)
        self.ij=c[g.i]*K+c[g.j];self.ji=c[g.j]*K+c[g.i]
        self.pairdata=[]
        for i,j in [(g.i,g.j),(g.j,g.i)]:
            p,q,s,t0=[r0[:,None] for r0 in (g.p[i],g.p[j],g.s[i],g.s[j])]
            def go(y):
                x=g.x
                f=charge(p,q,s,t0,x,y,D,extra)
                if K==1:return f
                scale=r-p*L[i,None]-q*L[j,None]
                v=t-p*L[i,None]*s-q*L[j,None]*t0
                h=np.stack([scale*s*w*(2*x-1)**j0 for j0 in range(D+2) for w in (1,y)]+[v*(2*x-1)**j0 for j0 in range(2,2+extra)],axis=-1)
                return np.concatenate([f,h],axis=-1)
            f0=go(0)
            f1=go(1)-f0
            self.pairdata.append((f0,f1))
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.w;l=self.l
        A,B,C,D,R,F,G,V,lam=Z[m:-7].reshape(-1,9).T
        L=1-g.colors
        W=Z[:m].reshape(-1,d)
        H=Z[-7];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        def dot(t,w):
            return np.einsum('ijk,ik->ij',t,W[w])
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a+=L[j,None]*(F[i,None]+G[i,None]*t+V[i,None]*(1/(9*q)-1))+L[i,None]*(F[j,None]+G[j,None]*s+V[j,None]*(1/(9*p)-1))
        a=a-dot(f0,self.ij)-dot(h0,self.ji)-.5*g.al*(1-g.x)*(lam[i,None]*t+lam[j,None]*s)
        b=C[i,None]-dot(f1,self.ij);c=C[j,None]-dot(h1,self.ji)
        viol=a+b*g.y+c*g.z+(H+.5*(lam[i]+lam[j])[:,None])*g.Q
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
            E[r,m+9*first[:,None]+np.arange(9)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,L[second],L[second]*g.s[second],L[second]*(1/(9*g.p[second])-1),.5*(cost-g.al*(1-x)*g.s[second])],axis=1)
            E[r,d*orientation[bad,None]+np.arange(d)]-=v0[bad,k]+v1[bad,k]*yy[:,None]
        E[:,-7]=cost;add(self.a,E)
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
def run(m,b,r,t,n0,N,GG,loops,D=2,extra=2):
    K=int(os.getenv("COL",1))
    g=grid0(m,N,b,r,t,n0)
    a=Moment(g,r,t,n0,D,extra,color=K>1)
    rng=np.random.default_rng(42);t0=clock()
    pool=[];cuts=[];tags=[]
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(rng.choice(len(initial),GG,replace=False))
    if os.getenv('FOCUS'):sel=np.unique(np.r_[sel,0:35,386:418])
    ranges=[(m,b),(b,10*m)] if K>1 else [(m,10*m)]
    for h in sel:
        rr,_,f,_=initial[h]
        for c in itertools.product(range(K),repeat=3):
            if K>1 and (c.count(0)>n0 or c.count(1)>9-n0):continue
            limits=[ranges[i] for i in c]
            so,B=make(rr,alpha=g.al,bounds=limits)
            q=so.solve()
            if 'Solved' not in str(q.status):continue
            V=np.zeros((a.m,12))
            for i,j in itertools.permutations(range(3),2):
                k=3-i-j;z=2*i+(j-i-1)%3
                p0=a.w*(K*c[i]+c[j])
                V[p0:p0+a.d]+=f[z]
                if K>1 and c[k]==0:V[p0+a.d:p0+a.w]+=f[z,-(a.w-a.d):]
            pool.append((h,c,so,V))
            cuts.append(V@q.x[:12]);tags.append(('init',h,c))
    print('types',ranges,'grid',N,g.n,g.w,'trips',len(pool),'free',a.m,'time',clock()-t0,flush=True)
    a.addtrips(cuts,tags)
    rng.shuffle(pool)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for h,c,so,V in pool:
            so.update(q=np.r_[-z@V,np.zeros(10)])
            u=so.solve()
            if 'Solved' not in str(u.status):continue
            worst=max(worst,-u.obj_val)
            if -u.obj_val>1e-6:
                cuts.append(V@u.x[:12]);tags.append(('trip',h,c,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
if __name__=='__main__':run(*map(float,sys.argv[1:5]),*map(int,sys.argv[5:]))
