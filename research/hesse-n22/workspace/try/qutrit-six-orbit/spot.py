from together import *
rng=np.random.default_rng(763)
def frame():
    W=np.linalg.qr(rng.normal(size=(N,3))+1j*rng.normal(size=(N,3)))[0]
    V=W/np.linalg.norm(W,axis=1)[:,None]
    u=3*np.sum(abs(W)**2,axis=1)
    A=np.eye(3)-V[:,:,None]*V[:,None,:].conj()
    return V,u,A
def evaluation():
    V,u,A=frame()
    p=np.array(list(itertools.permutations(range(N))))
    g=V.conj()@V.T
    z=V.conj()[None]@A@V.T
    @memo(None)
    def val(t):
        k,e,a,b,x=t
        if k:return 0
        y=np.prod(u[p]**e,axis=1).astype(complex)
        if a<0:y*=2
        else:y*=z[p[:,0],p[:,b],p[:,a]]
        for i,j in x:y*=g[p[:,i],p[:,j]]
        return np.mean(y).real
    def apply(col):return sum(val(t)*float(c) for t,c in col.items())
    return apply
def debug(tag,d,a,b,c,show=True):
    start()
    t=np.load(tag+'.npz')
    X=t['x'];Z=t['z']
    C,B,s,keys,sc,tr,ids=sdp.wt.assemble(blocks(d,a,b,c,(1-Q(os.getenv('VIS','.79313')))/3))
    X=X/sc
    apply=evaluation()
    y=np.array([apply({t:1}) for t in ids])
    print('full residual',np.linalg.norm(B@X+C@Z),'cost',y@(B@X),'aim',y@(C@Z))
    print('target',y@C[:,-1],'identity',np.max(abs(y@C[:,:-1]),initial=0))
    val=(y@B)*sc
    r=[]
    pos=0
    for name,n in zip(keys,s):
        h=n*(n+1)//2
        if np.max(abs(X[pos:pos+h]))<1e-4:
            pos+=h
            continue
        def to(a):
            k,l=np.tril_indices(n)
            Z=np.zeros((n,n));Z[k,l]=Z[l,k]=a[pos:pos+h]
            return Z
        risk=to(val);weight=to(X*sc)
        r.append((np.sum(risk*weight),np.linalg.eigvalsh(risk)[0],np.linalg.eigvalsh(weight)[0],np.trace(weight),str(name)))
        pos+=h
    assert pos==len(X)
    for row in sorted(r)[:10]:print(*(round(float(f),7) for f in row[:-1]),row[-1][:160])
if __name__=='__main__':debug(sys.argv[1],*map(int,sys.argv[2:6]))
