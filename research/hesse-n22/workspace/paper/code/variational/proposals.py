"""Primal feasible-block and dual-majorant proposals at diagnostic endpoints."""
from landscape import *
from itertools import combinations
import gzip
p=Path(__file__).resolve().parent;L=10**10
def encode(x):return np.rint(np.stack((x.real,x.imag),axis=-1)*L).astype(np.int64).tolist()
def proof(f):
    n=len(f);val,W,atoms=setup(n,False,True)(f);dual=[]
    # Use rounded data as the exact defining witness.
    W=(W+W.conj().transpose(0,2,1))/2
    W=np.rint(W.real*L)/L+1j*np.rint(W.imag*L)/L
    for ix in combinations(range(n),2):
        a,b=W[list(ix)];s,V=np.linalg.eigh(a-b)
        Y=b+(V*np.maximum(s,0))@V.conj().T
        dual.append([ix,encode(Y),[0,0]])
    for ix in combinations(range(n),3):
        Y=cp.Variable((3,3),hermitian=True);t=cp.Variable(3)
        P=cp.Problem(cp.Minimize(cp.real(cp.trace(Y))+cp.sum(t)),
                     [Y+t[k]*np.eye(3)-W[i]>>0 for k,i in enumerate(ix)]+[t[2]==0])
        P.solve(solver='CLARABEL',max_threads=1,tol_gap_abs=1e-10,tol_feas=2e-11)
        dual.append([ix,encode(Y.value),np.rint(t.value*L).astype(int).tolist()])
    return dict(f=encode(f),v=round(val*L),W=encode(W),dual=dual,primal=[[ix,round(w*L),[encode(a) for a in aa]] for ix,w,aa in atoms])
def run():
    rows=[]
    for k,r in enumerate(json.loads((p/'flag_scout.json').read_text())):
        if r['history'][-1]<.81:rows.append((f'flag-{k}',r))
    for n in range(5,10):
        for k,r in enumerate(json.loads((p/f'alternate{n}.json').read_text())):
            if r['visibilities'][-1]<.81:rows.append((f'alternate-{n}-{k}',r))
    data={k:proof(np.array(r['frame_real'])+1j*np.array(r['frame_imag'])) for k,r in rows}
    (p/'endpoints.gz').write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':run()
