"""Produce strictly feasible proposals at the tested visibility; replay uses integers."""
from level2 import *
import gzip
def produce(rec):
    f=np.array(rec['rows']);f=f[:,:,0]+1j*f[:,:,1];n=len(f);real=not np.any(f.imag)
    if real:f=f.real
    E=[np.outer(r,r.conj()) for r in f];v=.8371 if rec["kind"]=="flag02" else .84
    d=4;N=16;eye=np.eye(N);swap=np.arange(N).reshape(d,d).T.ravel()
    def flip(X):return X[swap,:][:,swap]
    ix=[(k*d+l,(k*d+a)*N+a*d+l) for k,l,a in itertools.product(range(d),repeat=3)]
    C=sparse.csr_matrix((np.ones(len(ix)),tuple(zip(*ix))),shape=(d*d,N*N))
    rows=[[] for _ in f];cs=[];variables={};t=cp.Variable()
    target=[np.kron(v*A+(1-v)*np.eye(d)*np.trace(A).real/d,np.eye(d)) for A in E]
    for i,j in itertools.combinations_with_replacement(range(n),2):
        R=cp.Variable((N,N),symmetric=True) if real else cp.Variable((N,N),hermitian=True)
        variables[i,j]=R
        cs.append(R-t*E[i].trace().real*E[j].trace().real*eye>>0);rows[i].append(R)
        if i==j:cs.append(R==flip(R))
        else:rows[j].append(flip(R));cs.append(C@cp.vec(R,order='C')==0)
    cs += [sum(r)==X for r,X in zip(rows,target)]
    pr=cp.Problem(cp.Maximize(t),cs)
    pr.solve(solver='SCS',eps=2e-7,max_iters=5000,time_limit_secs=100)
    R={k:(var.value+var.value.conj().T)/2 for k,var in variables.items()}
    for i,j in itertools.combinations(range(n),2):
        A=R[i,j];J=(C@A.ravel()).reshape(d,d)
        B=(2*J-np.trace(J).real*np.eye(d)/d)/d
        Z=np.kron(np.eye(d),B)[swap,:]
        R[i,j]=A-(Z+Z.conj().T)/2
    def missing(i):
        return target[i]-sum(R[i,j] if i<j else flip(R[j,i]) for j in range(n) if j!=i)
    D=[missing(i)-flip(missing(i)) for i in range(n)]
    for i,j in itertools.combinations(range(n),2):R[i,j]+=(D[i]-D[j])/(2*n)
    for i in range(n):R[i,i]=missing(i)
    floor=min(np.linalg.eigvalsh(A).min() for A in R.values())
    print(n,rec['kind'],pr.status,'min',floor,flush=True)
    if floor<=0:return
    scale=10**13;a,b=np.triu_indices(N)
    pack=lambda z:np.rint(z*scale).astype('int64').tolist()
    content=dict(scale=scale,v=str(v),frame=[pack(f.real),pack(f.imag)],real=bool(real),blocks=[[pack(A[a,b].real)]+([] if real else [pack(A[a,b].imag)]) for A in R.values()])
    (out/('proof_'+rec['kind']+'_'+str(n)+'.gz')).write_bytes(gzip.compress(json.dumps(content,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':
    for p in sorted(out.glob('h2_*.json')):
        produce(json.loads(p.read_text()))
