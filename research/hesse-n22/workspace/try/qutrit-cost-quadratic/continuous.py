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
from polygon import polygon
class Pair(Program):
    def __init__(self,g,D,extra,d):
        polygon(g)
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
        # Exact extremum candidates for each sampled overlap: polygon edges and stationary point.
        x=g.x;Y=g.y;V=g.z
        kap=(s-t)/(s+t);dist=1-np.sqrt(1-kap*kap)
        hq=(1-np.sqrt(1-x)+x*dist*np.sqrt(1-x))*.5
        RQ=s*(hq-.5*x*kap)
        SQ=t*(hq+.5*x*kap)
        L=H+.5*(lam[i]+lam[j])[:,None]
        b+=L*RQ;c+=L*SQ
        def value(y,z):
            return a+y*(b+by*y+bc*z)+z*(c+bz*z)
        vv=value(Y,V);hh=vv.argmax(0)
        sel=(hh,np.arange(len(i))[:,None],np.arange(x.shape[1])[None,:])
        opt=vv[sel];yy=Y[sel];zz=V[sel]
        for j0 in range(len(Y)):
            for k0 in range(j0):
                Y0=Y[j0];Z0=V[j0];dy=Y[k0]-Y0;dz=V[k0]-Z0
                t2=by*dy*dy+bz*dz*dz+bc*dy*dz
                t1=vv[k0]-vv[j0]-t2
                good=(t2<0)&(t1>0)&(t1<-2*t2)
                if not good.any():continue
                q0=np.divide(-.5*t1,t2,out=np.zeros_like(t1),where=good)
                val=vv[j0]+.5*t1*q0
                better=good&(val>opt)
                np.copyto(opt,val,where=better)
                np.copyto(yy,Y0+q0*dy,where=better)
                np.copyto(zz,Z0+q0*dz,where=better)
        det=4*by*bz-bc*bc
        good=(by<0)&(bz<0)&(det>1.e-16)
        u=1-x;K=(1-2*g.al)*s-g.al*t;J=(1-2*g.al)*t-g.al*s
        y0=np.divide(bc*c-2*bz*b,det,out=np.zeros_like(det),where=good)
        z0=np.divide(bc*b-2*by*c,det,out=np.zeros_like(det),where=good)
        good&=(y0>=0)&(z0>=0)&(y0<=Y.max(axis=0)+1e-10)&(z0<=V.max(axis=0)+1e-10)
        good&=(y0*s+z0*t<=g.v*(s+t)*np.sqrt(u)+1e-10)&(y0*s-z0*t>=u*(s-t-K)-1e-10)&(y0*s-z0*t<=u*(s-t+J)+1e-10)
        val=value(y0,z0)
        better=good&(val>opt)
        np.copyto(opt,val,where=better);np.copyto(yy,y0,where=better);np.copyto(zz,z0,where=better)
        mx=opt.max()
        bad=np.flatnonzero(opt.max(1)>2e-7)
        if not self.fixed:bad=np.arange(len(i))
        if not len(bad):return mx,0
        k=opt[bad].argmax(1);idx=(bad,k);x=g.x[idx];y=yy[idx];z=zz[idx];cost=(RQ*yy+SQ*zz)[idx]
        E=np.zeros((len(bad),l));r=np.arange(len(bad))[:,None]
        for nodes,other,yy,zz in [(i,j,y,z),(j,i,z,y)]:
            first,second=nodes[bad],other[bad]
            E[r,m+6*first[:,None]+np.arange(6)]+=np.stack([np.ones_like(x),x,yy,g.s[second],1/(9*g.p[second])-1,.5*(cost-g.al*(1-x)*g.s[second])],axis=1)
            E[:,:d]-=quad(g.p[first],g.p[second],g.s[first],g.s[second],x,yy,zz,self.D,self.ext)
        E[:,-4]=cost;add(self.a,E)
        for h1_,r1_,k1_ in zip(y,bad,k):
            self.fixed.add((int(h1_),int(r1_),int(k1_)))
            self.tags.append(('pair',h1_,r1_,k1_))
        return mx,len(bad)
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
