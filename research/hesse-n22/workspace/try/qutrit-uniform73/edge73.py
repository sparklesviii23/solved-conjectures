"""Numerical LP for a rational interval proof. Vertices of a relaxed polygon, sampled overlaps."""
from experiment import *
from master import add,hi
from oracle import basis
from tilt import cost
from time import perf_counter as clock
def nodes(N,L,v,ml,mh,normalized=False):
    R=3/(1-v)-2
    P=np.linspace(0,1/3,N+1)
    if os.getenv('POWER'):P=(P*3)**float(os.getenv('POWER'))/3
    hi=R*(ml if normalized else mh)
    S=np.geomspace(ml,hi,L+1)
    if os.getenv('CHEB'):S=ml*(hi/ml)**((1-np.cos(np.linspace(0,np.pi,L+1)))*.5)
    pts=[];ix={};cells=[]
    means=[ml/mh,1.] if normalized else [1.]
    for i,p in enumerate(P[:-1]):
        low=(1-v)*means[0]/(v*(2-3*p))
        high=min((1+2*v)/(1-v+3*v*p),ml+(1-ml)/max(p,1e-10))
        for j,s in enumerate(S[:-1]):
            if s<=high+1e-10 and S[j+1]>=low-1e-10:
                z=[]
                for a,b in [(i,j),(i,j+1),(i+1,j),(i+1,j+1)]:
                    if (a,b) not in ix:ix[a,b]=len(pts);pts.append((a,b))
                    z.append(ix[a,b])
                cells.append(z)
    return P,S,pts,np.array(cells),means
def indices(P,S,pts,v,ml):
    a=(1-v)/3
    ip,js=np.array(pts).T
    p=P[ip];s=S[js];pl=P[np.maximum(ip-1,0)];sl=S[np.maximum(js-1,0)];sh=S[np.minimum(js+1,len(S)-1)]
    i,j=np.triu_indices(len(p))
    c1=1-2*a-a*sl[j]/sh[i];c2=1-2*a-a*sl[i]/sh[j]
    ok=(c1>=-1.e-10)&(c2>=-1.e-10)&(pl[i]*(sl[i]-ml)+pl[j]*(sl[j]-ml)<=1-ml+1.e-9)
    i,j=i[ok],j[ok]
    X=np.minimum(1,np.maximum(0,(1-3*pl[i])*(1-3*pl[j]))/np.maximum(9*pl[i]*pl[j],1.e-10))
    return p,s,sl,sh,i,j,X,c1[ok],c2[ok]
def gridx(X,c1,c2,sl,sh,tl,th,v,nx):
    span1=c1*c1/(c1+c2*th/sl+1e-15)
    span2=c2*c2/(c2+c1*sh/tl+1e-15)
    x1=(1-c1)/(1-span1);x2=(1-c2)/(1-span2)
    x=np.stack([X*np.sin(np.pi*l/(2*nx))**2 for l in range(nx+1)]+[np.minimum(X,x1),np.minimum(X,x2),X*0+.25])
    x=np.minimum(x,X)
    floor=np.minimum(1,np.minimum(sl/th,tl/sh))
    ux=np.minimum(1-x,c1-span1*x);uy=np.minimum(1-x,c2-span2*x)
    cap=(1+floor)*v*np.minimum.reduce([(1+z*z-x)/(2*z) for z in (.5,.65,.8,.95)])+(1-floor)*(1-x)
    return x,np.minimum(ux,cap),np.minimum(uy,cap),cap
def row(P,S,pts,cells,v,cap,means,d,l):
    a=(1-v)/3;ip,js=np.array(pts).T;p=P[ip];s=S[js]
    inv3,inv2=basis(3),basis(2)
    Q=np.array([[1-u,u] for u in np.linspace(0,1,4)])
    R=np.array([[1-u,u] for u in np.linspace(0,1,3)])
    W=np.einsum('ia,jb->ijab',Q,R).reshape(4,3,4)
    pv=np.einsum('ijk,nk->nij',W,p[cells]);sv=np.einsum('ijk,nk->nij',W,s[cells])
    rows=[]
    for mean in means:
        M=np.empty((len(cells),4,3,24))
        for i in range(4):
            w=W[None,:,:,i]
            M[:,:,:,5*i]=w*(-3*pv*(1-pv))
            M[:,:,:,5*i+1]=w*(-pv*(1-3*pv))
            M[:,:,:,5*i+2]=w*(-pv)
            M[:,:,:,5*i+3]=w*(-3*pv*(mean-pv*sv))
            M[:,:,:,5*i+4]=w*(-pv*(a*sv-(.5-a)*cap))
        M[:,:,:,20]=-pv*(2*a*mean-v*cap/3)
        M[:,:,:,21]=1-9*pv
        M[:,:,:,22]=pv*(sv-mean)
        M[:,:,:,23]=pv
        values=np.einsum('ai,bj,nijk->nabk',inv3,inv2,M)
        if os.getenv('POINTS'):values=M
        if os.getenv('CORNERS'):values=M[:,::3,::2]
        mat=values.reshape(len(cells),-1,24)
        idx=np.hstack([(d+5*cells[:,:,None]+np.arange(5)).reshape(len(cells),20),np.broadcast_to(l-4+np.arange(4),(len(cells),4))])
        mat[np.abs(mat)<1.e-12]=0.
        V=sparse.csr_matrix((mat.ravel(),np.broadcast_to(idx[:,None],mat.shape).ravel(),np.arange(0,mat.size+1,24)),shape=(mat.size//24,l))
        V.eliminate_zeros();rows.append(V)
    return sparse.vstack(rows).tocsr()
class LP:
    def __init__(self,N,L,v,ml,mh,normalized=False,nx=24,K=1,d=35):
        self.v=v;self.alpha=(1-v)/3;self.ml=ml;self.mh=mh
        self.d=d;cap=ml if normalized else mh
        self.P,self.S,self.pts,self.cells,self.means=P,S,pts,cells,means=nodes(N,L,v,ml,mh,normalized)
        self.n=n=len(pts)
        self.l=l=d+5*n+4
        self.a=a=hi.Highs()
        for k,r in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():a.setOptionValue(k,r)
        lo,up=np.array([(-200.,200.)]*d+([(-500.,500.)]*4+[(0.,500.)])*n+[(0.,500.),(-500.,0.),(-500.,500.),(-500.,500.)]).T.copy()
        a.addCols(l,np.r_[np.zeros(l-1),-1.],lo,up,0,[],[],[])
        V=row(P,S,pts,cells,v,cap,means,d,l);add(a,V)
        U=np.zeros((len(cells)*2,l));r=np.arange(len(cells)*2)
        U[r,d+5*cells[:,::2].ravel()+4]=1;U[r,d+5*cells[:,1::2].ravel()+4]=-1
        add(a,U)
        self.p,self.s,sl,sh,self.i,self.j,X,c1,c2=indices(P,S,pts,v,ml)
        i,j=self.i,self.j
        self.p1,self.p2,self.s1,self.s2=p,q,s,t=self.p[i],self.p[j],self.s[i],self.s[j]
        self.x,self.ux,self.uy,self.cap=x,y,z,r=gridx(X,c1,c2,sl[i],sh[i],sl[j],sh[j],v,nx)
        h=np.sqrt(1-x)
        gx,gy=cost(x,h,s,t,sl[i],sh[i],sl[j],sh[j],K)
        self.qy=(1-h)*.5*s-gx;self.qz=(1-h)*.5*t-gy
        self.K=K;self.first=True
    def setup(self,t):
        x=self.x;v=self.v;p,q,s,w=self.p1,self.p2,self.s1,self.s2
        from proof import directed
        a=directed(t,p,q,x,0)
        b=directed(t,q,p,x,0)
        self.base=s*a+w*b
        self.cy=s*(directed(t,p,q,x,1)-a);self.cz=w*(directed(t,q,p,x,1)-b)
    def sep(self,Z):
        l=self.l;d=self.d;i,j=self.i,self.j
        p,q,s,t=self.p1,self.p2,self.s1,self.s2
        x=self.x;al=self.alpha
        A,B,C,D,L=Z[d:-4].reshape(-1,5).T
        w=Z[-4]+.5*(L[i]+L[j])
        cy=C[i]-self.cy+w*self.qy;cz=C[j]-self.cz+w*self.qz
        U,V,R=self.ux,self.uy,self.cap
        y=np.where(cy>0,np.where(cy>=cz,U,np.minimum(U,R-V)),0.)
        z=np.where(cz>0,np.where(cz>cy,V,np.minimum(V,R-U)),0.)
        val=A[i]+A[j]+D[i]*t+D[j]*s+(B[i]+B[j])*x-self.base-.5*al*(L[i]*t+L[j]*s)*(1-x)+cy*y+cz*z
        peak=val.max(0);mx=peak.max()
        bad=np.flatnonzero(peak>1.5e-7)
        if self.first:bad=np.arange(len(i));self.first=False
        if not len(bad):return mx,0
        if len(bad)>1800:
            bad=bad[np.argpartition(-peak[bad],1799)[:1800]]
        idx=val[:,bad].argmax(0),bad
        x,y,z,c=x[idx],y[idx],z[idx],self.qy[idx]*y[idx]+self.qz[idx]*z[idx]
        i,j,p,q,s,t=[r[bad] for r in (i,j,p,q,s,t)]
        v0=-charge(p,q,s,t,x,y,2,0)-charge(q,p,t,s,x,z,2,0)
        a=np.stack([np.ones_like(x),x,y,t,.5*(c-al*(1-x)*t)],axis=1)
        b=np.stack([np.ones_like(x),x,z,s,.5*(c-al*(1-x)*s)],axis=1)
        mat=np.hstack([v0,a,b,c[:,None]])
        inds=np.hstack([np.broadcast_to(np.arange(d),v0.shape),d+5*i[:,None]+np.arange(5),d+5*j[:,None]+np.arange(5),np.full((len(i),1),l-4)])
        V=sparse.csr_matrix((mat.ravel(),inds.ravel(),np.arange(0,mat.size+1,mat.shape[1])),shape=(len(i),l))
        V.sum_duplicates();V.eliminate_zeros();add(self.a,V)
        return mx,len(bad)
    def cost(self,t,lim=100):
        a=self.a;ix=np.arange(self.d,dtype=np.int32)
        a.changeColsBounds(self.d,ix,t,t)
        self.setup(t)
        for it in range(lim):
            a.run()
            if a.getModelStatus()!=hi.HighsModelStatus.kOptimal:a.clearSolver();a.run()
            assert a.getModelStatus()==hi.HighsModelStatus.kOptimal,a.getModelStatus()
            sol=a.getSolution()
            z=np.array(sol.col_value)
            mx,k=self.sep(z)
            if not k:return z,-np.array(sol.col_dual[:self.d]),mx,it
        raise RuntimeError('incomplete')
if __name__=='__main__':
    f=np.load(sys.argv[1]);t0=clock()
    for arg in sys.argv[2:]:
        a,b=map(int,arg.split(','))
        e=LP(a,b,float(f['v']),.4,float(os.getenv('END',.4)),normalized='NORM' in os.environ,nx=int(os.getenv('NX',25)))
        z,c,mx,k=e.cost(f['t'])
        print(a,b,e.n,len(e.i),z[-1],c@f['t'],mx,k,clock()-t0,flush=True)
