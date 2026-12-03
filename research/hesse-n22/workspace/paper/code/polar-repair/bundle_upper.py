"""Refine all-pair upper proposals using grouped polar support cuts."""
from certgen import *
from hermitian_data import symmetrize
def run(name):
 f=getframe(name);S,U,q,H,G=rawdata(f);qq=np.repeat(q,d:=f.shape[1]);n=len(f)
 D=prep(f);(_,W0,*_),_=fit(f,D,stages=[(.01/n,80),(.001/n,130)])
 prev=p/f'pairdual_{name}.gz'
 if prev.exists():
    rr,ii=json.loads(gzip.decompress(prev.read_bytes()))['W'];W0=(np.array(rr)+1j*np.array(ii))/SCALE
 W0=W0-W0[0];base=pack(W0)
 E=f[:,:,None]*f[:,None,:].conj();Dr=E.trace(axis1=1,axis2=2).real[:,None,None]*np.eye(d)/d
 weights=np.r_[np.ones(d),2*np.ones(d*d-d)];E0=pack(E-Dr)*weights;T0=pack(Dr)*weights;H=H*weights
 def scores(x):return H@x.T
 rng=np.random.default_rng(44);groups=np.array_split(rng.permutation(len(H)),32)
 def cuts(x):
    s=scores(x);sel=s.argmax(1);A=np.zeros((len(groups),n,d*d))
    for j,ii in enumerate(groups):np.add.at(A[j],sel[ii],H[ii]*qq[ii,None])
    return A
 allcuts=[cuts(base)];edge=list(itertools.combinations(range(n),2))
 binary=max(np.trace(W0[j]).real+np.linalg.eigvalsh(W0[i]-W0[j]).clip(0).sum() for i,j in edge)
 best=max(binary,qq@scores(base).max(1))-np.sum(base*T0)
 W=cp.Variable((n,d*d));As=[unpack(W[i],d) for i in range(n)]
 cap=cp.Variable();z=cp.Variable(len(groups));con=[cp.sum(cp.multiply(W,E0))==1,W[0]==0,cp.sum(z)<=cap]
 for i,j in edge:
    Y=cp.Variable((d,d),hermitian=True);con+=[Y>>0,Y-As[i]+As[j]>>0,cp.real(cp.trace(Y+As[j]))<=cap]
 for it in range(25):
    A=allcuts[-1].reshape(len(groups),-1)
    con +=[A@cp.reshape(W,(n*d*d,),order='C')<=z]
    bound=.0008 if it<4 else .002
    pr=cp.Problem(cp.Minimize(cap-cp.sum(cp.multiply(W,T0))),con+[cp.abs(W-base)<=bound])
    try:pr.solve(solver='CLARABEL',max_threads=1)
    except cp.error.SolverError:break
    if W.value is None:break
    x=W.value.copy();mats=np.array([a.value for a in As]);mats-=mats[0].copy();Z=[];binary=-np.inf
    for i,j in edge:
        e,V=np.linalg.eigh(mats[i]-mats[j]);B=(V*e.clip(0))@V.conj().T+1e-9*np.eye(d);Z.append(B);binary=max(binary,np.trace(B+mats[j]).real)
    ub=max(qq@scores(x).max(1),binary)-np.sum(x*T0)
    if ub<best:
        best=ub;base=x
        if ub<.66:
            (p/f'pairdual_{name}.gz').write_bytes(gzip.compress(json.dumps(symmetrize(dict(W=packc(mats),Z=packc(np.array(Z))))).encode(),mtime=0))
    print(name,it,ub,best,flush=True);allcuts.append(cuts(x))
if __name__=='__main__':run(sys.argv[1])
