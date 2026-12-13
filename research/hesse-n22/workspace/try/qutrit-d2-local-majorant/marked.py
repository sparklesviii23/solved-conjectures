"""Local compensated determinant majorization. All numbers are floating point."""
from channels import *
from scipy.optimize import linprog
from oracle import solver,ah,vh,instance
from scipy.sparse import csc_matrix
class Extreme:
    def __init__(self,Q,w,d=0.,prices=None):
        # The 23 real coordinates are 3 costs on 2-planes, H traceless, three offsets.
        M=np.eye(23)
        B=np.zeros((3,23,3,3),complex)
        B[:,:12]=linear_plane(Q)[:,:12]
        B[:,12:20]=-H
        B[:,20:]=-I[:,:,None,None]*I
        T=np.zeros((3,23));T[:,:12]=traces[:,:12]
        mats=[T.sum(axis=0)] if prices is None else [T]
        count=1 if prices is None else 3
        cones=[cl.ZeroConeT(count)]
        for i in [0,4,8]:
            mats.append(np.stack([(1-2*d)*(M[i]+M[i+1]),M[i]-M[i+1],2*M[i+2],2*M[i+3]]))
            cones.append(cl.SecondOrderConeT(4))
        for b in B:
            mats.append(psd(b).T)
            cones.append(cl.PSDTriangleConeT(6))
        self.w=w
        self.q=np.r_[np.zeros(20),-np.ones(3)]*w
        A=-csc_matrix(np.vstack(mats))
        b=np.zeros(A.shape[0]);b[:count]=-1 if prices is None else -np.asarray(prices)
        self.form=(A,b,cones)
        self.s=cl.DefaultSolver(csc_matrix((23,23)),self.q,A,b,cones,solver(1.e-9))
    def cut(self,y):
        self.q[:12]=y
        q=self.q/max(self.w,np.max(abs(y)),1.e-6)
        self.s.update(q=q)
        r=self.s.solve()
        if 'Solved' not in str(r.status):
            cfg=solver(1.e-8);cfg.chordal_decomposition_enable=False;cfg.equilibrate_enable=False
            r=cl.DefaultSolver(csc_matrix((23,23)),q,*self.form,cfg).solve()
        if 'Solved' not in str(r.status) and max(r.r_prim,r.r_dual,abs(r.obj_val-r.obj_val_dual))>1.e-6:
            raise ArithmeticError((r.status,r.r_prim,r.r_dual,r.obj_val,r.obj_val_dual))
        a=np.array(r.x[:12])
        return a,self.w*sum(r.x[20:])
def det(R):return (1-R[:,0])*(1-R[:,1])*np.maximum(1.-R[:,2]**2-R[:,3]**2,0.)
def panel(R,args,k=2,d=0.):
    R=np.array(R)
    g,Q=build(R)
    w=det(R)**k
    X,f=features(R,*args)
    B=[Extreme(q,t,d) if t>1.e-14 else None for q,t in zip(Q,w)]
    return R,X,f,B,w
def first(Q):
    # Equal prices, isotropic costs
    val,_,_=instance(False,1.e-9).eval(Q@adj(Q)/2,np.full(3,1/3))
    return val
def sep(X,B,w,c,d=0.,prices=None):
    Y=np.einsum('mki,k->mi',X,c)
    T=Y.reshape(-1,3,4)
    h=T[:,:,0]+T[:,:,1]
    z=np.sqrt((T[:,:,0]-T[:,:,1])**2+T[:,:,2]**2+T[:,:,3]**2)
    j=((h-z*(1-2*d))/2).argmin(axis=1)
    A=np.zeros_like(Y).reshape(-1,3,4)
    L=np.arange(len(Y))
    B0=T[L,j].copy()
    Z=B0[:,0]-B0[:,1]
    B0[:,0]=Z;B0[:,1]=-Z
    A[L,j]=(np.array([1.,1.,0.,0.])-(1-2*d)*B0/np.maximum(z[L,j],1.e-20)[:,None])/2.
    if prices is not None:
        B0=T.copy()
        Z=B0[:,:,0]-B0[:,:,1];B0[:,:,0]=Z;B0[:,:,1]=-Z
        A=prices[:,:,None]*(np.array([1.,1.,0.,0.])-(1-2*d)*B0/np.maximum(z,1.e-20)[:,:,None])/2.
    a=A.reshape(-1,12)
    loss=np.zeros(len(Y))
    for i,b in enumerate(B):
        if b is not None:
            try:a[i],loss[i]=b.cut(Y[i])
            except ArithmeticError:
                print(i,b.w,Y[i],flush=True);raise
    return np.einsum('mi,mi->m',Y,a)-loss,a,loss
def lp(G,b,w,f,cap,reg):
    n=G.shape[1];m=n-f
    out=linprog(np.r_[np.zeros(f),np.full(m,reg),1.],A_ub=-np.c_[G,w],b_ub=-b,bounds=[(-cap,cap)]*f+[(0.,cap)]*m+[(0.,.5)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
    if not out.success:raise RuntimeError(out.message)
    return out.x[:-1],out.x[-1],-out.ineqlin.marginals
def fit(tag,count=20,n=3,hn=4,lev=0,card=1,batch=7,k=2,d=0.,seed=2412):
    start=time.perf_counter()
    args=(9,n,hn,lev,card)
    R,X,f,B,w=panel(list(special(10))+list(generate(batch,seed)),args,k,d)
    A=np.tile(np.array([1.,1.,0.,0.]*3)/6,(len(R),1))
    J=np.arange(len(R));_,Q=build(R)
    b=w*np.array([first(q)if y>1.e-14 else 0 for q,y in zip(Q,w)])
    G=np.einsum('mki,mi->mk',X,A)
    print(tag,len(R),len(G[0]),f,args,k,d,flush=True)
    for it in range(count):
        c,alpha,mu=lp(G,b,w[J],f,.15,3.e-6)
        val,a,loss=sep(X,B,w,c,d)
        v=val+w*alpha
        l=np.where(v<-5.e-8)[0]
        print(it,len(G),np.count_nonzero(mu>1.e-6),round(alpha,10),round(1-3*alpha,9),len(l),round(v.min(),9),'t',round(time.perf_counter()-start,2),flush=True)
        if it%3==0 or len(l)==0 or it+1==count:
            np.savez_compressed(tag,R=R,J=J,A=A,b=b,w=w,mu=mu,c=c,alpha=alpha,args=args,k=k,d=d,slack=v)
        if not len(l):break
        G0=np.einsum('mki,mi->mk',X,a)
        G=np.r_[G,G0[l]];b=np.r_[b,loss[l]];J=np.r_[J,l];A=np.r_[A,a[l]]
if __name__=='__main__':
    fit(sys.argv[1],*[f(x) for f,x in zip([int]*6+[float,float,int],sys.argv[2:])])
