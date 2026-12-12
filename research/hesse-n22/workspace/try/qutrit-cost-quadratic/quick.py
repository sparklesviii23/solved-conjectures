"""Numerical moments of cost entries for 3/4. Pair tests only at sampled polygon vertices."""
from lift import *
from seed import directions
def coordinates(r,B):
    P=r[:,:,None]*r[:,None,:].conj()
    ts=np.eye(13)[1::4]
    vals={}
    for i,j in itertools.permutations(range(3),2):
        v=np.zeros(13)
        v[1+4*i:5+4*i]=np.einsum('dab,ba->d',B[i],P[j]).real
        vals[i,j]=v
    return P,ts,vals
def buildQ(r,m,alpha=1/12,style='full'):
    M,B=losing(r,alpha)
    h=m*(1/alpha-2)
    P,t,vals=coordinates(r,B)
    I0=np.eye(13)[0]
    Gen=[I0];lin=[I0]
    for v in t:
        Gen.append(v-m*I0)
        lin.extend([v-m*I0,h*I0-v])
    if style=='full':Gen.extend([h*I0-v for v in t])
    for i,j in itertools.permutations(range(3),2):
        v=vals[i,j]
        w=t[i]*(1-np.trace(P[i]@P[j]).real)-v
        u=(1-2*alpha)*t[i]-alpha*t[j]-v
        if sum(abs(v))<1e-8:continue
        lin.extend([v,w,u])
        if style in ('full','directed','both'):Gen.append(v)
        if style in ('full','both'):Gen.append(w)
    a,b=np.tril_indices(13);d=len(a)
    Mat=np.zeros((d,13,13))
    Mat[np.arange(d),a,b]=Mat[np.arange(d),b,a]=1.
    n=d+10*len(Gen)
    rows=[];cones=[]
    def add0(x,C):
        rows.append(np.column_stack([x,np.zeros((len(x),n-d))]));cones.append(C)
    add0((I0@Mat@t.sum(0))[None],cl.ZeroConeT(1))
    add0(np.diag(np.where(a==b,1,np.sqrt(2))),cl.PSDTriangleConeT(13))
    L=np.stack(lin)
    x,y=np.triu_indices(len(L),1)
    G=(L@Mat@L.T)[:,x,y].T
    G=np.vstack([G]+[Mat[:,i,i]-np.trace(Mat[:,i+1:i+4,i+1:i+4],axis1=1,axis2=2) for i in [1,5,9]])
    add0(G,cl.NonnegativeConeT(len(G)))
    for l,z in enumerate(Gen):
        F=np.zeros((22,n))
        F[:12,:d]=(Mat@z)[:,1:].T
        F[12:,d+10*l:d+10*(l+1)]=np.eye(10)
        rows.append(M@F)
        cones.extend([cl.SecondOrderConeT(4)]*3+[cl.PSDTriangleConeT(6)]*9)
    rows=np.vstack(rows)
    b=np.zeros(len(rows));b[0]=-1
    opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=1
    opt.tol_feas=2e-8;opt.tol_gap_abs=1e-8;opt.tol_gap_rel=1e-8
    opt.chordal_decomposition_enable=False
    sol=cl.DefaultSolver(sparse.csc_matrix((n,n)),np.zeros(n),-sparse.csc_matrix(rows),b,cones,opt)
    return sol,B,n,Mat
def qform(r,B,Mat,D=2,extra=2):
    H=features(r,B,D,extra)
    F=form(r,B,D,extra)
    base=np.hstack([Mat[:,0,1:],Mat[:,1::4,1:].reshape(len(Mat),36),Mat[:,0,:1]])
    E=F@base.T
    P,t,vals=coordinates(r,B)
    L=np.zeros((2*H.shape[1],len(Mat)))
    for i in range(3):
        for j in [(i+1)%3,(i+2)%3]:
            A=H[2*i+(j-i-1)%3]
            L+=np.vstack([A@(Mat@v)[:,1:].T for v in (vals[i,j],vals[j,i])])
    return np.vstack([E,L])
def quad(p,q,s,t,x,y,z,D=2,extra=2):
    return np.concatenate([amend(p,q,s,t,x,y,D,extra),charge(p,q,s,t,x,y,D,extra)*(s*y)[...,None],charge(p,q,s,t,x,y,D,extra)*(t*z)[...,None]],axis=-1)
class Pair(Program):
    def __init__(self,g,D,extra,d):
        master.charge=amend
        w=9*(D+1)+2*(D+2)+extra
        a1=lambda *args: np.pad(amend(*args),((0,0),(0,0),(0,2*w)))
        master.charge=a1
        self.ext=extra
        super().__init__(g,1,D,d-w+extra)
        self.w=w
    def paircuts(self,Z):
        g=self.g;m=self.m;d=self.d;l=self.l
        A,B,C,D,R,lam=Z[m:-4].reshape(-1,6).T
        tcoef=Z[:m]
        W=tcoef[-2*self.w:].reshape(2,-1)
        H=Z[-4];i,j=g.i,g.j
        p,q,s,t=[r[:,None] for r in (g.p[i],g.p[j],g.s[i],g.s[j])]
        (f0,f1),(h0,h1)=self.pairdata
        a=(A[i]+A[j])[:,None]+(B[i]+B[j])[:,None]*g.x+D[i,None]*t+D[j,None]*s+R[i,None]*(1/(9*q)-1)+R[j,None]*(1/(9*p)-1)
        a=a-(f0+h0)@tcoef-.5*g.al*(1-g.x)*(lam[i,None]*t+lam[j,None]*s)
        def gt(B,v):return B[:,:,:self.w]@W[v]
        b=C[i,None]-f1@tcoef-s*(gt(f0,0)+gt(h0,1))
        c=C[j,None]-h1@tcoef-t*(gt(h0,0)+gt(f0,1))
        by=-s*gt(f1,0);bz=-t*gt(h1,0);bc=-s*gt(h1,1)-t*gt(f1,1)
        viol=a+b*g.y+c*g.z+(H+.5*(lam[i]+lam[j])[:,None])*g.Q+by*g.y**2+bz*g.z**2+bc*g.y*g.z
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
        for nodes,other,yy,zz in [(i,j,y,z),(j,i,z,y)]:
            first,second=nodes[bad],other[bad]
            E[r,m+6*first[:,None]+np.arange(6)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,.5*(cost-g.al*(1-x)*g.s[second])],axis=1)
            E[:,:d]-=quad(g.p[first],g.p[second],g.s[first],g.s[second],x,yy,zz,self.D,self.ext)
        E[:,-4]=cost;add(self.a,E)
        for h1_,r1_,k1_ in zip(h,bad,k):
            self.fixed.add((int(h1_),int(r1_),int(k1_)))
            self.tags.append(('pair',h1_,r1_,k1_))
        return v.max(),len(bad)
def rays(z,m,h):
    u=z[::4]
    if min(u)<0 or min(u)*h<m*max(u)-1e-8:return []
    a=m/min(u);b=h/max(u)
    return [np.outer(np.r_[1.,t*z],np.r_[1.,t*z])[np.tril_indices(13)]/t for t in (a,b,np.sqrt(a*b))]
def go(m,N,GG,loops,D=2,extra=2):
    t0=clock()
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[m*np.geomspace(1,10,N+1),1]),lo=m)
    pool=[];cuts=[]
    rng=np.random.default_rng(42)
    pre=np.load(os.environ['PRE'])['Z'][:199] if os.getenv('PRE') else None
    initial=collect(0,g.al,D,extra,42)
    sel=np.sort(np.random.default_rng(42).choice(len(initial),GG,replace=False))
    if os.getenv('FOCUS'):
        sel=np.unique(np.r_[sel,0:35,386:418])
    for i in sel:
        r,se,_,base=initial[i]
        so,B,n,Mat=buildQ(r,m,g.al,os.getenv('STYLE','directed'))
        u=so.solve()
        if 'Solved' not in str(u.status):continue
        F=qform(r,B,Mat,D,extra)
        pool.append((so,F,n))
        cuts.append(F@u.x[:91])
        cuts.extend(F@w for w in rays(np.array(base),m,m*10))
        if pre is not None:
            so.update(q=np.r_[-pre@F,np.zeros(n-91)])
            cand=so.solve()
            if 'Solved' in str(cand.status): cuts.append(F@cand.x[:91])
        for h in range(int(os.getenv('RAND',0))):
            se.update(q=np.r_[rng.normal(size=12),np.zeros(10)])
            su=se.solve()
            if 'Solved' in str(su.status):cuts.extend(F@w for w in rays(np.array(su.x[:12]),m,m*10))
    if os.getenv('LOAD'):cuts.extend(np.load(os.environ['LOAD'])['cuts'])
    a=Pair(g,D,extra,len(F))
    a.addtrips(cuts,[('init',i) for i in range(len(cuts))])
    print('quadratic',m,N,len(pool),g.n,g.w,a.d,clock()-t0,flush=True)
    saved=list(cuts)
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z,cuts=saved)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(so,F,n) in enumerate(pool):
            so.update(q=np.r_[-z@F,np.zeros(n-91)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-6:
                cuts.append(F@r.x[:91]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        saved.extend(cuts)
        a.addtrips(cuts,tags)
if __name__=='__main__':go(float(sys.argv[1]),*map(int,sys.argv[2:]))
