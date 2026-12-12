"""Experimental positive kernel cuts at a fixed pivot. Samples only."""
from master import *
import master
from scipy.special import eval_jacobi
D=2;extra=2;nbase=37
def kernels(x,y,h,prod,U,V,S,Y,Z):
    # x=trXY,y=trXZ,h=trYZ, prod=trXYZ, U=trA YZ, V=trA YXZ, S=trA, Y=trAY, Z=trAZ.
    # U,V,U-V PSD kernels from Y operating on each supported eigenvector.
    # prod and conjugate are PSD. h gives scalar inner product.
    B=[S,U,V,U-V,prod*S,prod*U,prod.conjugate()*U,prod*V,prod.conjugate()*V]
    for k in range(int(os.getenv('DEG',2))+1):
        harmonic=eval_jacobi(k,1,0,2*h-1)/(k+1)
        for H in B:
            for a,b in [(1,1),(x,y),(1-x,1-y),(x-.25,y-.25)]:
                yield (a*b*H*harmonic).real
    # projector Y projected to X perpendicular plane, centered variants via I.
    for k in range(1,3):
        harmonic=eval_jacobi(k,1,0,2*h-1)/(k+1)
        for a in [.25,.5,.75]:
            for e in [1,1-x]:
                f=e if isinstance(e,int) else 1-y
                yield ((U-V-a*(e*Z+f*Y)+a*a*e*f*S)*harmonic).real
def newfeatures(r,basis):
    base=features(r,basis,D,extra).sum(0)
    P=r[:,:,None]*r[:,None,:].conj()
    h=[]
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        X,Y,Z=P[i],P[j],P[k]
        B=basis[i]
        def t(M):return np.trace(M)
        def c(M):return np.einsum('dab,ba->d',B,M)
        f=np.stack(list(kernels(t(X@Y).real,t(X@Z).real,t(Y@Z).real,t(X@Y@Z),c(Y@Z),c(Y@X@Z),c(I),c(Y),c(Z))))
        h.append(f)
    # factor 2 for both ordered terms
    return np.vstack([base,2*np.hstack(h)])
def diagonal(p,q,s,t,x,y,D,_):
    base=charge(p,q,s,t,x,y,D,extra)
    L=np.stack([np.broadcast_to(z,x.shape) for z in kernels(x,x,1+x*0,x,s*y,x*s*y,s,s*y,s*y)],axis=-1)
    return np.concatenate([base,-q[:,:,None]*L],axis=-1)
def run(lo,N,loops,nr=0,D=2):
    t0=clock()
    g=Grid(19,np.linspace(1/(3*N),1/3,N),np.unique(np.r_[lo*np.geomspace(1,10,N+1),1]),lo=lo)
    pool=collect(nr,g.al,D,extra,403)
    fs=np.array([newfeatures(v[0],v[1].basis if False else make(v[0],alpha=g.al)[1]) for v in pool])
    nf=fs.shape[1]
    master.charge=diagonal
    a=Program(g,1,D,extra+nf-nbase)
    for k in range(nbase,nf):a.a.changeColBounds(k,0,2)
    print('kernel',lo,N,len(pool),g.n,g.w,nf,flush=True)
    a.addtrips([f@v[3] for f,v in zip(fs,pool)],[('init',i) for i in range(len(pool))])
    for it in range(loops):
        Z,mx=a.solve();z=Z[:a.m]
        print(it,'margin %.7g gap %.3g rows %d time %.2f'%(Z[-1],mx,len(a.tags),clock()-t0),'active',np.sum(z[nbase:]>1e-8),end=' ',flush=True)
        if Z[-1]<1e-7:
            print('blocked',flush=True);break
        worst=0.;cuts=[];tags=[]
        for i,(_,so,_,_) in enumerate(pool):
            so.update(q=np.r_[-z@fs[i],np.zeros(10)])
            r=so.solve()
            if 'Solved' not in str(r.status):continue
            worst=max(worst,-r.obj_val)
            if -r.obj_val>1e-7:
                cuts.append(fs[i]@r.x[:12]);tags.append(('trip',i,it))
        print('max trip',worst,len(cuts),flush=True)
        if not cuts:break
        a.addtrips(cuts,tags)
    if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),Z=Z)
if __name__=='__main__':run(float(sys.argv[1]),*map(int,sys.argv[2:]))
