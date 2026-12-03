from certgen import *
from hermitian_data import symmetrize
def run(name,canonical=False):
    f=getframe(name);S,U,q,H,G=rawdata(f);n,d=f.shape;D=prep(f);M=len(G);q=np.repeat(q,d)
    E=f[:,:,None]*f[:,None,:].conj();white=E.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(d)/d
    W=cp.Variable((n,d*d));A=[unpack(W[i],d) for i in range(n)]
    edge=list(itertools.combinations(range(n),2));cap=cp.Variable()
    wt=pack(E-white);z=pack(white);weight=np.r_[np.ones(d),2*np.ones(d*d-d)]
    if canonical:
        L=np.zeros_like(wt);np.add.at(L,S.ravel(),q[:,None]*H)
        pol=cp.sum(cp.multiply(W,weight*L))
    else:pol=q@cp.max((H*weight)@W.T,axis=1)
    con=[cp.sum(cp.multiply(W,weight*wt))==1,W[0]==0,pol<=cap]
    for i,j in edge:
        Z=cp.Variable((d,d),hermitian=True)
        con +=[Z>>0,Z-A[i]+A[j]>>0,cp.real(cp.trace(Z+A[j]))<=cap]
    pr=cp.Problem(cp.Minimize(cap-cp.sum(cp.multiply(W,weight*z))),con)
    pr.solve(solver='CLARABEL',max_threads=1)
    W=np.array([a.value for a in A]);W=W-W[0];Z=[]
    for i,j in edge:
        e,U=np.linalg.eigh(W[i]-W[j]);Z.append((U*e.clip(0))@U.conj().T+1e-8*np.eye(d))
    prefix='canondual' if canonical else 'pairdual'
    print(name,pr.value,flush=True)
    (p/f'{prefix}_{name}.gz').write_bytes(gzip.compress(json.dumps(symmetrize(dict(W=packc(W),Z=packc(np.array(Z))))).encode(),mtime=0))
if __name__=='__main__':
 for name in sys.argv[1:]:run(name.removeprefix('c@'),name.startswith('c@'))
