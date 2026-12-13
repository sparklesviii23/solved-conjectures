from fit import *
from scipy.optimize import minimize
import poly
def evaluate(G,z,args):return features(G,np.zeros((len(G),3)),*args)[0]@z
def reducepoly(args):
    F=poly.template(*map(int,args))
    N=max(max(key) for f in F for key in f)+1
    R=np.zeros((len(F),N,N,N,3))
    for j,f in enumerate(F):
        for key,v in f.items():R[(j,)+key]=v
    return R
def polygrad(R,z):
    P=np.einsum('t,tijkl->ijkl',z,R)
    n=len(P)
    X=np.zeros((5,n,n,n,3));X[0]=P
    for i in range(4):
        t=np.moveaxis(X[i+1],i,-1);q=np.moveaxis(P,i,-1)
        t[...,:-1]=q[...,1:]*np.arange(1,q.shape[-1])
    return X
def coords(z):
    a,b,h,g=z[:4]
    x,y,v=np.cos(a),np.cos(b),np.cos(h)
    r,s,t=np.sin(a),np.sin(b),np.sin(h)
    w=np.exp(1j*g)
    L=np.array([[1.,0.,0.],[x,r,0.],[y,s*v*w,s*t]])
    d=np.array([[0,0,0],[-r,x,0],[-s,y*v*w,y*t],[0,-s*t*w,s*v],[0,1j*s*v*w,0]])
    D=(r*s*t)**2
    m=x*y+r*s*v*w
    M=np.array([x*x,y*y,abs(m)**2,D])
    dM=np.array([[-2*x*r,0,2*(m.conjugate()*(-r*y+x*s*v*w)).real,2*r*x*(s*t)**2],[0,-2*y*s,2*(m.conjugate()*(-x*s+r*y*v*w)).real,2*s*y*(r*t)**2],[0,0,2*(m.conjugate()*(-r*s*t*w)).real,2*t*v*(r*s)**2],[0,0,-2*x*y*r*s*v*w.imag,0]])
    return L,d,M,dM
def loss(z,F,margin=0,view=False):
    L,d,M,dM=coords(z)
    v=z[4:];t=v@v;u=v*v/t
    q,s,r=np.linalg.svd(u[:,None]*L)
    val=sum(s);U=q@r
    D=M[-1];rho=M[:3]-.25
    if view:return M,D*D*(9*val*val-T),u
    g=np.einsum('ij,ij->i',L.conj(),U).real
    G=18*val*D*D*(2*v/t)*(g-val)
    y=u[:,None]*U.conj()
    p=18*val*D*D*np.array([d[1]@y[1],d[2]@y[2],d[3]@y[2],d[4]@y[2]]).real
    b=M[:,None]**np.arange(F.shape[1])
    K=np.einsum('tijkl,i,j,k,l->t',F,b[0],b[1],b[2],b[3,:3])
    f=D*D*(9*val*val-T)-K[0]-margin*(rho@rho+D*(D-.375)**2)
    B=-K[1:];B[3]+=2*D*(9*val*val-T)-margin*(D-.375)*(3*D-.375)
    B[:3]-=2*margin*rho
    return f,np.concatenate([p+dM@B,G])
def search(F,count=100,seed=163,margin=0):
    rng=np.random.default_rng(seed)
    ans=[]
    for j in range(count):
        z=rng.uniform(size=7)*np.pi/2
        if j%4==0:z[2]=0
        if j%4==1:z[3]=0
        if j%4==2:z[1]=np.pi/2
        if j%6==0:z[3]=np.pi
        z[4:]=1+(z[4:]-.75)*.6
        res=minimize(loss,z,args=(F,margin),jac=True,method='L-BFGS-B',options=dict(maxiter=120,ftol=1.e-14,gtol=1.e-9))
        M,b,u=loss(res.x,F,view=True)
        ans.append((res.fun,np.r_[np.sort(M[:3]),M[3]],b,u))
    return sorted(ans,key=lambda t:t[0])
def check(tag,count):
    d=np.load(tag+'.npz');args=d['args'];z=d['coef']
    F=polygrad(reducepoly(args),z)
    rng=np.random.default_rng(77)
    for k in range(5):
        h=rng.normal(size=7);u=rng.normal(size=7)
        M,b,w=loss(u,F,view=True)
        a,g=loss(u,F)
        assert abs(b-evaluate(M[None],z,args)[0]-a)<1.e-9
        eps=2.e-6
        right=(loss(u+eps*h,F)[0]-loss(u-eps*h,F)[0])/(2*eps)
        assert abs(right-g@h)<1.e-6
    t=time.perf_counter()
    A=search(F,count)
    bad=np.array([a[0]<-1.e-7 for a in A])
    print("trials",count,"miss",bad.sum(),"minimum",A[0][0],"time",time.perf_counter()-t)
    seen=set()
    for f,M,b,u in A:
        k=tuple(M.round(4))
        if k in seen:continue
        seen.add(k)
        if len(seen)<=6:print(round(f,9),M.round(6),b,u.round(5))
if __name__=="__main__":check(sys.argv[1],int(sys.argv[2]))
