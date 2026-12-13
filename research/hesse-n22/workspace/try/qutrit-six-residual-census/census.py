from expand import *
from itertools import combinations
def coordinates(V,a):
    G=V.conj()@V.T
    i=np.argmin((abs(G)**2).sum(axis=1))
    u=np.roll(np.arange(3),-i)
    G=G[u][:,u];a=a[u]
    x,y=np.minimum(1.,abs(G[0,1:])**2)
    ph=np.exp(-1j*np.angle(G[0]))
    r=(G[1,2]*np.conj(ph[1])*ph[2]-np.sqrt(x*y))/np.sqrt(max((1-x)*(1-y),1.e-25))
    r/=max(1.,abs(r))
    R=np.array([x,y,r.real,abs(r.imag),0.,*a])
    W=build(R[None])[0][0]
    assert np.max(abs(abs(G)**2-abs(W.conj()@W.T)**2))<1.e-7
    return R
def poses():
    d=np.load('../qutrit-interpolation-stress/corpus.npz')
    for i in np.where(d['n']==6)[0]:
        V=d['rays'][i,:6];a=d['weights'][i,:6]
        assert np.max(abs((col(a)*outer(V,V)).sum(axis=0)-I))<1.e-6
        yield d['frame_id'][i],V,a
def random(rng,real=False):
    while True:
        V=rng.normal(size=(6,3))
        if not real:V=V+1j*rng.normal(size=(6,3))
        Y=np.linalg.qr(V)[0]
        a=np.linalg.norm(Y,axis=1)**2
        if a.min()<.13174 or np.sort(a)[:2].sum()<.38715 or np.max(a)>.99518 or not 1.512<a@a<2.25:continue
        return Y/np.sqrt(a)[:,None],a
def check(r,maxit=4):
    # Start with the partial deletion constraints. Add spectral splits.
    F=filters(r[None],1)[0]
    w=[]
    for j in range(maxit+1):
        v,t,c,z,u=optimize(r,F,2)
        if 'Infeasible' in str(t):return j,-1.
        if not 'Solved' in str(t):return j,np.nan
        if v<-1.e-6 or j==maxit:return j,v
        s,U,_=propose(r,c,13)
        if s.min()>1.e-8 and s.min()>.9*v:return j,v
        F=np.vstack([F,U[s<v].reshape(-1,12)])
    raise ValueError
def run(N,seed):
    rng=np.random.default_rng(seed)
    t0=time.perf_counter()
    labels=[];R=[];Z=[]
    frames=list(poses())+[(f"rand{i}",*random(rng,i%2==1))for i in range(N)]
    for name,V,a in frames:
        G=[coordinates(V[list(J)],a[list(J)])for J in combinations(range(6),3)]
        W=np.array([check(g) for g in G])
        y=W[:,1];k=W[:,0]
        print(name,"B",round(a@a,6),"min",np.nanmin(y),"base",sum((y<0)&(k==0)),"new",sum((y<0)&(k>0)),"unknown",sum(~np.isfinite(y)),"seconds",round(time.perf_counter()-t0,2),flush=True)
        labels.append(name);R.append(G);Z.append(W)
    np.savez("census.npz",labels=labels,rows=R,results=Z)
if __name__=="__main__":run(*map(int,sys.argv[1:]))
