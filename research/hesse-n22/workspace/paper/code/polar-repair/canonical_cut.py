"""Find two separating half-lines per default for the one-variable canonical test."""
from certgen import *
def run(key):
    f=getframe(key);D=basis(f);ids,q,G=D;n,d=f.shape
    E=f[:,:,None]*f[:,None,:].conj();white=E.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(d)/d
    L0=np.zeros_like(E);np.add.at(L0,ids,q[:,None,None]*G)
    def feasible(v,b):
        T=white+v*(E-white)
        def loss(l):
            e=np.linalg.eigvalsh(T-l*L0)
            return max(-np.min(e[:,0]),l-1+sum(e[i,-1] for i in range(n) if i!=b))
        res=minimize_scalar(loss,bounds=(0,1),method='bounded')
        return min(res.fun,loss(0),loss(1))<0
    v=canonical(f,D)
    for b in range(n):
        if feasible(v,b):
            l,h=v,1.
            for _ in range(25):
                mid=(l+h)/2
                if feasible(mid,b):l=mid
                else:h=mid
            v=max(l,v)
    vu=(int(v*1e6)+100)/1e6;cuts=[]
    den=10**8
    for b in range(n):
        inds=np.flatnonzero(np.arange(n)!=b);T=white+vu*(E-white)
        def gap(l):
            e=np.linalg.eigvalsh(T-l*L0)
            return min(e[:,0].min(),1-l-e[inds,-1].sum())
        opt=minimize_scalar(lambda l:-gap(l),bounds=(0,1),method='bounded',options={'xatol':1e-13})
        pool=[]
        for l in [0,1,*np.linspace(0,1,11),*[np.clip(opt.x+off,0,1) for off in [0,-.0001,.0001,-1e-7,1e-7]]]:
            e,V=np.linalg.eigh(T-l*L0)
            row=lambda i,k:[np.rint(V[i,:,k].real*den).astype(np.int64).tolist(),np.rint(V[i,:,k].imag*den).astype(np.int64).tolist()]
            for i in range(n):
                a=np.vdot(V[i,:,0],T[i]@V[i,:,0]).real;h=-np.vdot(V[i,:,0],L0[i]@V[i,:,0]).real
                if abs(h)>1e-15:pool.append((a,h,[[i,row(i,0)]]))
            a=1-sum(np.vdot(V[i,:,-1],T[i]@V[i,:,-1]).real for i in inds)
            h=-1+sum(np.vdot(V[i,:,-1],L0[i]@V[i,:,-1]).real for i in inds)
            if abs(h)>1e-15:pool.append((a,h,[[int(i),row(i,-1)] for i in inds]))
        best=[]
        for sign in [1,-1]:
            sl=[(a,h,r) for a,h,r in pool if h*sign>0]
            if sl:best.append(max(sl,key=lambda z:-z[0]/z[1]*sign)[2])
        cuts.append(best)
    (p/f'cut_{key}.gz').write_bytes(gzip.compress(json.dumps(dict(v=round(vu*1e6),cuts=cuts)).encode(),mtime=0))
if __name__=='__main__':
 for name in sys.argv[1:]:run(name)
