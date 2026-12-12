from master import *
from cone import make
import itertools
def heavy(r,s0,m,N,nx=16):
    # Mark one maximal probability, keep all ties admissible.
    S=np.unique(np.r_[m*np.geomspace(1,10,N+1),1.])
    pp=np.unique(np.r_[np.linspace(1/(3*N),r,N),1/9])
    # use existing grid domain, shift duplicates a few ulps for array selection
    a0=r+1.e-14
    S=np.unique(np.r_[S,s0])
    g=Grid(nx,np.r_[pp,a0],S,m)
    keep=((g.p!=a0)&((g.s!=s0)|np.isin(g.s,np.unique(np.r_[m*np.geomspace(1,10,N+1),1.]))))|((g.p==a0)&(g.s==s0))
    keep&=(g.p*(g.s-m)+r*(s0-m)<=1-m+1e-10)|(g.p==a0)
    ind=np.flatnonzero(keep);f=np.cumsum(keep)-1
    e=keep[g.i]&keep[g.j]&~((g.p[g.i]==a0)&(g.p[g.j]==a0))
    e&=(g.p[g.i]*(g.s[g.i]-m)+g.p[g.j]*(g.s[g.j]-m)+r*(s0-m)<=1-m+1e-10)|(g.p[g.j]==a0)
    g.x=g.x[e];g.y=g.y[:,e];g.z=g.z[:,e];g.Q=g.Q[:,e]
    g.i=f[g.i[e]];g.j=f[g.j[e]];g.w=len(g.i)
    g.n=len(ind);g.s=g.s[ind];g.p=g.p[ind];g.colors=(g.p==a0).astype(int);g.p[g.colors>0]=r
    assert g.colors.sum()==1
    return g
class Heavy(Program):
    def __init__(self,g,r,s0,D=2,extra=2,radius=1,count=True):
        self.g,self.K,self.D,self.extra=g,2,D,extra
        self.d=d=9*(D+1)+2*(D+2)+extra
        # shared terms for 00,01,10 + additional 00 scalar terms conditional on third color 1
        self.b=b=2*(D+2)+extra
        self.m=m=3*d+b
        n=g.n
        self.l=l=m+7*n+5
        self.a=a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-radius,radius)]*m+([(-50,50)]*4+[(-20,20),(0,50),(-50,50)])*n+[(0,50),(-50,0),(-50,50),(-50,50),(-50,50)]).T.copy()
        if not count:lo[m+4:-5:7]=0;up[m+4:-5:7]=0
        a.addCols(l,obj,lo,up,0,[],[],[])
        y=np.zeros((n,l));ix=np.arange(n)
        y[ix[:,None],m+7*ix[:,None]+np.arange(7)[None]]=np.stack([-3*(1-g.p),-3*(1/3-g.p),np.full(n,-1.),-3*(1-g.p*g.s),-3*(8/9-1+g.p),-(g.al*g.s-(.5-g.al)*g.hi),-3*r*(1-g.colors)],axis=1)
        y[:,-5:]=np.stack([np.full(n,g.v*g.hi/3-2*g.al),1/g.p-9,g.s-1,g.colors-r,np.ones(n)],axis=1)
        add(a,y)
        self.nrow=n;self.tags=[('node',i) for i in range(n)]
        self.fixed=set()
        c=g.colors
        self.ij=c[g.i]*2+c[g.j];self.ji=c[g.j]*2+c[g.i]
        self.pairdata=[]
        for i,j in [(g.i,g.j),(g.j,g.i)]:
            p,q,s,t=[r0[:,None] for r0 in (g.p[i],g.p[j],g.s[i],g.s[j])]
            def go(y):
                x=g.x
                f=charge(p,q,s,t,x,y,D,extra)
                scale=r*(1-c[i,None]-c[j,None])
                h=np.stack([scale*s*w*(2*x-1)**j0 for j0 in range(D+2) for w in (1,y)]+[scale*s0*(2*x-1)**j0 for j0 in range(2,2+extra)],axis=-1)
                return np.concatenate([f,h],axis=-1)
            f0=go(0)
            f1=go(1)-f0
            self.pairdata.append((f0,f1))
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.d;l=self.l
        A,B,C,D,R,lam,W0=Z[m:-5].reshape(-1,7).T
        W=np.hstack([Z[:3*d].reshape(-1,d),np.tile(Z[3*d:m],(3,1))])
        H=Z[-5];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        def dot(t,w):
            return np.einsum('ijk,ik->ij',t,W[w])
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a=a+(W0[i]*g.colors[j]+W0[j]*g.colors[i])[:,None]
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
            E[r,m+7*first[:,None]+np.arange(7)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,.5*(cost-g.al*(1-x)*g.s[second]),g.colors[second]],axis=1)
            U=v0[bad,k]+v1[bad,k]*yy[:,None]
            E[r,d*orientation[bad,None]+np.arange(d)]-=U[:,:d]
            E[:,3*d:m]-=U[:,d:]
        E[:,-5]=cost;add(self.a,E)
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
def cases(m,s0,GG,g,D=2,extra=2):
    K=2;d=9*(D+1)+2*(D+2)+extra;b=2*(D+2)+extra
    rng=np.random.default_rng(42)
    pool=[];cuts=[];tags=[]
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(rng.choice(len(initial),GG,replace=False))
    for h in sel:
        r,_,f,_=initial[h]
        for c in [(0,0,0),(1,0,0),(0,1,0),(0,0,1)]:
            limits=[(m,m*10) if not i else (s0,s0) for i in c]
            so,B=make(r,alpha=g.al,bounds=limits)
            q=so.solve()
            if 'Solved' not in str(q.status):continue
            k=[c[i]*2+c[(i+j)%3] for i in range(3) for j in (1,2)]
            V=np.zeros((3*d+b,12))
            for z in range(6):
                V[d*k[z]:d*(k[z]+1)]+=f[z]
                if not k[z] and sum(c):V[3*d:]+=f[z,-b:]
            pool.append((h,c,so,V))
            cuts.append(V@q.x[:12]);tags.append(('init',h,c))
    return pool,cuts,tags
def run(r,s0,m,N,GG,loops):
    g=heavy(r,s0,m,N)
    a=Heavy(g,r,s0)
    t0=clock()
    pool,cuts,tags=cases(m,s0,GG,g)
    print('marked contact',r,s0,m,'grid',N,g.n,g.w,'trips',len(pool),'free',a.m,'time',clock()-t0,flush=True)
    a.addtrips(cuts,tags)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:
            print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for h,c,so,V in pool:
            so.update(q=np.r_[-z@V,np.zeros(10)])
            w=so.solve()
            if 'Solved' not in str(w.status):continue
            worst=max(worst,-w.obj_val)
            if -w.obj_val>1e-6:
                cuts.append(V@w.x[:12]);tags.append(('trip',h,c,it))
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
if __name__=='__main__':run(*map(float,sys.argv[1:4]),*map(int,sys.argv[4:]))
