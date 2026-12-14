"""Float only. Project onto the fixed-margin coefficient equations in a Gram-dependent metric."""
import sys,os,inspect,time
sys.path.insert(0,'../qutrit-conditional-harmonics')
import spherical,solver
from solver import np,la,Chol,Temporary,tr,sym,schur_add
def metric(h,x,H,floor,power):
    l,U=np.linalg.eigh(h.unpack(x))
    h.G=U*np.maximum(l,floor)[:,None,:]**(power/2)
    h.M=h.G@tr(h.G)
    a,b=h.ab
    Z=np.zeros(h.shape)
    Z.ravel()[h.addr]=h.values
    Z[:,:,b,a]=Z[:,:,a,b]
    G=h.G[:,None]
    T=tr(G)@Z@G
    B=np.ascontiguousarray(T[:,:,a,b]*h.scale)
    schur_add(H,h.rows,B@tr(B))
def load(v):
    engine=spherical.setup()
    P=engine.joint(4,0,(1-v)/3,.4,3/(1-v)-2,12,10,6)
    blocks=[solver.Block(t) for t in P]
    D=np.vstack([b.constraints for b in blocks])
    _,s,Vh=la.svd(D[:,:-1],full_matrices=True)
    r=sum(s>1.e-7)
    Z=np.vstack([Vh[r:].T,np.zeros((1,Vh.shape[0]-r))])
    C=np.vstack([b.C@Z for b in blocks])
    U,s,Vh=la.svd(C,full_matrices=False)
    r=sum(s>1.e-9)
    Z=Z@(Vh[:r].T/s[:r])
    for b in blocks:
        b.U=b.C@Z
    print('prepared',Z.shape,flush=True)
    return blocks,Z,D
def polish(problem,src,dst,power=.75,floor=1e-10,steps=12,reset=0):
    blocks,Z,D=problem;data=np.load(src)
    z=data['z'].copy();x=data['x'];k=0
    z[:-1]-=la.lstsq(D[:,:-1],D@z,cond=1e-8)[0]
    for b in blocks:
        n=len(b.sc)
        b.x=np.r_[x[k:k+n]/b.sc,0.]
        k+=n
    assert k==len(x)
    best=np.inf
    for it in range(steps+1):
        err=[]
        for b in blocks:
            neg=0
            for h in b.groups:
                l,u=np.linalg.eigh(h.unpack(b.x));neg+=abs(l.clip(max=0)).sum()
                h.put((u*l.clip(0)[:,None,:])@tr(u),b.x)
            b.f=b.C@z+b.A@b.x;b.f[-1]=0
            err.append(abs(b.P[0]@z+b.P[1]@b.x[:-1]).sum())
            err.append(neg)
        score=err[0]+err[2]
        print('project',src,it,round(time.monotonic(),1),z[-1],*err,flush=True)
        if score<best:
            best=score;np.savez(dst,z=z,x=np.concatenate([b.sc*b.x[:-1] for b in blocks]))
        if score<z[-1]*1e-4 or it==steps:break
        if it==0 or reset and it%reset==0:
            W=[]
            for b in blocks:
                b.H.fill(0)
                for h in b.groups:metric(h,b.x,b.H,floor,power)
                b.H[:,-1]=0;b.H[-1,:]=0;b.H[-1,-1]=1
                b.K=Chol(b.H)
                W.append(b.K.lower(b.U))
            W=np.vstack(W)
            L=Chol(W.T@W)
        dz=-L.solve(W.T@np.concatenate([b.K.lower(b.f[:,None])[:,0] for b in blocks]))
        z+=Z@dz
        for b in blocks:
            y=b.A.T@b.K.solve(b.f+b.U@dz)
            for h in b.groups:h.put(h.M@h.unpack(y)@h.M,y)
            b.x-=y
if __name__=='__main__':
    P=load(float(sys.argv[1]))
    for src in sys.argv[2:]:
        polish(P,src+'.npz',src+'p',.65,1e-10,12)
