"""Helstrom fractional support step paired with the exact projective-hull formulation."""
from landscape import *
def helstrom(n,real):
    def par():return cp.Parameter((3,3),symmetric=True) if real else cp.Parameter((3,3),hermitian=True)
    def mat():return cp.Variable((3,3),symmetric=True) if real else cp.Variable((3,3),hermitian=True)
    W=[par() for i in range(n)];B=cp.Parameter();X=[mat() for i in range(n)];z=cp.Variable(nonneg=True)
    rr=(lambda x:x) if real else cp.real
    white=sum(rr(cp.trace(w))*rr(cp.trace(x))/3 for w,x in zip(W,X))
    sig=sum(rr(cp.trace(w@x)) for w,x in zip(W,X))
    prob=cp.Problem(cp.Minimize(B*z-white),[sum(X)==z*np.eye(3),sig-white==1]+[x>>0 for x in X])
    def apply(ws,b):
        for w,t in zip(W,ws):w.value=(t+t.conj().T)/2
        B.value=b;prob.solve(solver='CLARABEL',max_threads=1)
        if z.value is None:return None
        vals,V=np.linalg.eigh([x.value/z.value for x in X])
        f=V[:,:,-1]*np.sqrt(np.maximum(vals[:,-1:],1e-16))
        U,_,vh=np.linalg.svd(f,full_matrices=False)
        return U@vh
    return apply
def main(n):
    rows=[]
    for real in (True,False):
        solve=setup(n,real);update=helstrom(n,real);rng=np.random.default_rng(272+n+real)
        f=seed(n,'real' if real else 'complex',rng);vs=[]
        for _ in range(25):
            v,W=solve(f);vs.append(v)
            if v>.9999:break
            white=np.sum(W.trace(axis1=1,axis2=2).real*(abs(f)**2).sum(1)/3)
            sharp=sum(np.vdot(a,w@a).real for w,a in zip(W,f))
            b=white+v*(sharp-white)
            cand=update(W,b)
            if cand is None or vs[-1]<.790 or min((abs(cand)**2).sum(1))<1e-5:break
            if _==24:break
            f=cand
        rows.append(dict(real=real,visibilities=vs,frame_real=f.real.tolist(),frame_imag=f.imag.tolist()))
        Path(__file__).with_name(f'alternate{n}.json').write_text(json.dumps(rows))
        print(n,real,vs[-1],flush=True)
if __name__=='__main__':main(int(sys.argv[1]))
