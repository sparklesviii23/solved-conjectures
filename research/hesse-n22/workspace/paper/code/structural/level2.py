"""Numerical H2 diagnostic for Eq. (18)-(21), Brinster et al."""
import itertools,json,sys,time
from pathlib import Path
import numpy as np, cvxpy as cp
from scipy import sparse
out=Path(__file__).resolve().parent
def frame(n,kind):
    rng=np.random.default_rng(39218+n)
    if kind.startswith('flag'):
        z=np.zeros((10,4),complex)
        for i,j in itertools.product(range(3),repeat=2):
            z[3*i+j,(i+1)%3]=1/np.sqrt(6)
            z[3*i+j,(i+2)%3]=-np.exp(2j*np.pi*j/3)/np.sqrt(6)
        z[-1,-1]=1
        scale={'flag':.14,'flag02':.02,'flag06':.06}[kind]
        z+=scale*(rng.normal(size=z.shape)+1j*rng.normal(size=z.shape))
    elif kind=='root':
        z=[]
        for i,j in itertools.combinations(range(4),2):
            for sign in (-1,1):
                t=np.zeros(4);t[i]=1;t[j]=sign;z.append(t)
        z=np.array(z)/np.sqrt(6)+.045*rng.normal(size=(n,4))
    else:z=rng.normal(size=(n,4))
    return np.linalg.qr(z)[0]
def run(n,kind):
    f=frame(n,kind);d=4;N=16
    E=[np.outer(r,r.conj()) for r in f]
    perm=np.arange(N).reshape(d,d).T.flatten()
    # Row-major contraction: [Tr1(VR)]_{kl}=sum_a R_{ka,al}.
    ix=[(k*d+l,(k*d+a)*N+(a*d+l)) for k,l,a in itertools.product(range(d),repeat=3)]
    C=sparse.csr_matrix((np.ones(len(ix)),tuple(zip(*ix))),shape=(N,N*N))
    v=cp.Variable();rows=[[] for _ in f];cs=[v<=1,v>=0]
    for i,j in itertools.combinations_with_replacement(range(n),2):
        R=cp.Variable((N,N),hermitian=True) if kind.startswith('flag') else cp.Variable((N,N),symmetric=True)
        cs.append(R>>0);S=R[perm,:][:,perm];rows[i].append(R)
        if i==j:cs.append(R==S)
        else:rows[j].append(S);cs.append(C@cp.vec(R,order='C')==0)
    for i in range(n):
        W=E[i];D=np.eye(d)*np.trace(W).real/d
        cs.append(sum(rows[i])==np.kron(D,np.eye(d))+v*np.kron(W-D,np.eye(d)))
    pr=cp.Problem(cp.Maximize(v),cs)
    t=time.monotonic()
    pr.solve(solver='SCS',eps=2e-5,max_iters=2500,time_limit_secs=130)
    info=pr.solver_stats.extra_stats['info']
    rec=dict(n=n,kind=kind,status=pr.status,value=v.value.item(),time=time.monotonic()-t,primal=info['res_pri'],dual=info['res_dual'],gap=info['gap'],rows=np.stack([f.real,f.imag],axis=-1).tolist())
    (out/f'h2_{kind}_{n}.json').write_text(json.dumps(rec))
    print(n,kind,pr.status,v.value,info['res_pri'],flush=True)
if __name__=='__main__':run(int(sys.argv[1]),sys.argv[2])
