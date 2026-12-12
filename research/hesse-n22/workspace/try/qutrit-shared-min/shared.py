"""One common minimum cost as the default. Numerical pair separation."""
from master import *
import clarabel as cl
import itertools
def local(s,t,x,m,alpha=1/12):
    # homogeneous basis: 1,a=cost Y deviation for X /s, b=cost X deviation for Y /t, d=W00, e=W11, f=W01. W normalized.
    h,a,b,d,e,f=np.eye(6)
    u=1-x;w=np.sqrt(u*x);al=alpha
    # Plane represented by (trace,blochZ,blochX). Minimum and difference formulas are exact on the plane.
    A=s*np.stack([a,-a,a*0])
    B=t*np.stack([b,(1-2*x)*b,-2*w*b])
    C=m*np.stack([d+e,d-e,2*f])
    M=np.stack([A,B,C])
    S=np.array([s,t,m])[:,None]*h
    N=S-M[:,0]
    O=N-alpha*S;V=M[:,0]-2*alpha*S
    pos=[a,b,*N]
    # including both equal and different plane labels
    for i,j in itertools.product(range(3),repeat=2):pos.append(O[i]+V[j])
    cones=[cl.NonnegativeConeT(len(pos))]+[cl.SecondOrderConeT(3)]*10
    rows=[np.stack(pos),C/m]
    for i in range(3):
        for j,k in itertools.combinations(range(3),2):
            rows.append(np.vstack([2*O[i]+V[j]+V[k],M[j,1:]-M[k,1:]]))
    H=np.vstack(rows)
    opt=cl.DefaultSettings();opt.verbose=False;opt.max_threads=1
    opt.tol_feas=2e-8;opt.tol_gap_abs=1e-8;opt.tol_gap_rel=1e-8
    sol=cl.DefaultSolver(sparse.csc_matrix((5,5)),np.zeros(5),-sparse.csc_matrix(H[:,1:]),H[:,0],cones,opt)
    # y,z, dx, dy, Re tr WXY
    U=np.stack([h,u*a,u*b,d,x*d+u*e+2*w*f,x*d+w*f])
    return sol,U
def rows(p,q,s,t,x,U):
    h,y,z,d,e,c=U
    return np.stack([h,x*h,y,t*h,h/(9*q)-h,d,x*d,t*d,e,c,d/(9*q)-d])
def atnode(p,s,D):
    return np.array([1-p,1/3-p,1/3,1-p*s,p-1/9,(1-p)*D,(1/3-p)*D,(1-p*s)*D,1/3-p*D,(1/3-p)*D,(p-1/9)*D])
class Pair:
    def __init__(self,N,nx,m,D=2,extra=2,radius=1,only=False,addition=None,nadd=0):
        self.m=m
        self.D,self.extra=D,extra
        self.d=d=9*(D+1)+2*(D+2)+extra+nadd
        g=Grid(nx,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[m*np.geomspace(1,10,N+1),1]),lo=m)
        self.g=g
        self.l=l=d+11*g.n+4
        self.a=a=hi.Highs()
        for k,v in dict(output_flag=False,threads=1,primal_feasibility_tolerance=2e-8,dual_feasibility_tolerance=2e-8).items():a.setOptionValue(k,v)
        obj=np.r_[np.zeros(l-1),-1.]
        lo,up=np.array([(-radius,radius)]*d+[(-20,20)]*(11*g.n)+[(-20,0),(-20,20),(-20,20),(-20,20)]).T.copy()
        if only:lo[:d]=up[:d]=0
        a.addCols(l,obj,lo,up,0,[],[],[])
        A=np.zeros((2*g.n,l));self.tags=[]
        for i,(p,s) in enumerate(zip(g.p,g.s)):
            for k,f in enumerate((0,1-2*g.al-g.al*s/m)):
                A[i*2+k,d+11*i:d+11*i+11]=-3*atnode(p,s,f)
                A[i*2+k,-4:]=[1/p-9,s-1,f-1/3,1.]
                self.tags.append(('node',i,f))
        add(a,A)
        self.npairs=g.w
        self.layout=[];self.sols=[];self.bp=[];self.coords=[]
        mem={}
        for k,(i,j) in enumerate(zip(g.i,g.j)):
            p,q=g.p[i],g.p[j];s,t=g.s[i],g.s[j]
            for x in np.unique(g.x[k]):
                key=(s,t,x)
                if key not in mem:
                    so,U=local(s,t,x,m)
                    res=so.solve()
                    mem[key]=None if 'Solved' not in str(res.status) else (so,U,np.r_[1.,res.x])
                if mem[key] is None:continue
                so,U,pt=mem[key]
                c=charge(p,q,s,t,x,0,D,extra)
                h=charge(q,p,t,s,x,0,D,extra)
                V=(c+h)[:,None]*U[0]+(charge(p,q,s,t,x,1,D,extra)-c)[:,None]*U[1]+(charge(q,p,t,s,x,1,D,extra)-h)[:,None]*U[2]
                if addition is not None:V=np.vstack([V,addition(p,q,s,t,x,m,U)])
                R=np.vstack([-V,rows(p,q,s,t,x,U),rows(q,p,t,s,x,U[[0,2,1,4,3,5]])])
                self.bp.append(R);self.coords.append(pt);self.sols.append(so)
                self.layout.append((i,j,k,x))
        self.bp=np.array(self.bp)
        self.idx=np.array([np.r_[0:d,d+11*i:d+11*i+11,d+11*j:d+11*j+11] for i,j,k,x in self.layout])
        self.coords=np.array(self.coords)
        self.ki=np.array([k for i,j,k,x in self.layout]);self.active=np.arange(len(self.ki))
        self._add(np.arange(len(self.ki)),self.coords)
    def _add(self,sel,pt):
        y=np.einsum('ijk,ik->ij',self.bp[sel],pt)
        M=sparse.csr_matrix((y.ravel(),(np.repeat(np.arange(len(sel)),y.shape[1]),self.idx[sel].ravel())),shape=(len(sel),self.l))
        add(self.a,M)
        for k,t in zip(sel,pt):self.tags.append(('pair',int(k),t))
    def trips(self,C,tags):
        if not len(C):return
        add(self.a,sparse.hstack([sparse.csr_matrix(C),sparse.csr_matrix((len(C),self.l-self.d))]))
        self.tags+=tags
    def sep(self,x,tol=2e-6):
        F=np.einsum('ij,ijk->ik',x[self.idx],self.bp)
        w=[];z=[];err=0
        for k,f in enumerate(F):
            so=self.sols[k];scale=max(1e-5,max(abs(f)))
            so.update(q=-f[1:]/scale)
            u=so.solve()
            if 'Solved' not in str(u.status):continue
            val=f[0]-scale*u.obj_val
            if val>tol:w.append(k);z.append(np.r_[1.,u.x])
            err=max(err,val)
        if w:self._add(w,np.array(z))
        return err,len(w)
    def solve(self):
        self.a.run()
        assert self.a.getModelStatus()==hi.HighsModelStatus.kOptimal,self.a.getModelStatus()
        return np.array(self.a.getSolution().col_value)
def run(m,N,nx,loops,D=2,extra=2):
    t0=clock()
    only=bool(os.getenv('ONLY'))
    e=Pair(N,nx,m,D,extra,only=only)
    g=e.g
    pool=collect(0,g.al,D,extra,403) if not only else []
    F=np.array([v[2].sum(0) for v in pool])
    e.trips([f@v[3] for f,v in zip(F,pool)],[('init',i) for i in range(len(pool))])
    print('shared m',m,'nodes',g.n,g.w,'pairs',len(e.layout),'geometries',len(pool),'time',clock()-t0,flush=True)
    for it in range(loops):
        Z=e.solve();z=Z[:e.d]
        print(it,'margin %.7g rows %d time %.2f'%(Z[-1],len(e.tags),clock()-t0),end=' ',flush=True)
        if Z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(_,so,_,_) in enumerate(pool):
            so.update(q=np.r_[-z@F[i],np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(F[i]@r.x[:12]);tags.append(('trip',i,it))
        e.trips(cuts,tags)
        vv,k=e.sep(Z)
        print('max trip',worst,len(cuts),'pairs',vv,k,flush=True)
        if not cuts and not k:break
    if os.getenv('SAVE'):
        np.savez(os.getenv('SAVE'),Z=Z)
        v=-np.array(e.a.getSolution().row_dual)
        for k in np.argsort(-v)[:20]:
            tag=e.tags[k]
            if tag[0]=='pair':
                _,h,pt=tag;i,j,_,x=e.layout[h]
                print('pair',round(float(v[k]),5),np.round([g.p[i],g.p[j],g.s[i],g.s[j],x,*pt[1:]],4))
            elif tag[0]=='node':
                i=tag[1];print('node',round(float(v[k]),5),g.p[i],g.s[i],tag[-1])
            else:print(tag,round(float(v[k]),5))
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:]))
