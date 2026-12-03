"""Full fixed-POVM SDP, its dual sensitivity, and fixed partition SDPs."""
from atlas_io import *
from functools import lru_cache
from scipy import sparse
import clarabel
sys.path[:0] = [str(ROOT.parent / "qutrit-disproof-hunt"), str(ROOT.parent / "qutrit-partition-lemma/search")]
from full_sdp import FullSDP, B
from partition_sdp import PartitionSDP, marginals, projectors, TRIPLES, pack, BASIS

@lru_cache(None)
def fixed(n):
    return FullSDP(n)

def whiten(Y):
    eig,U=np.linalg.eigh(Y.conj().T@Y)
    return Y@(U*eig**-.5)@U.conj().T

def sensitivity(R,c,v,z):
    """Central differences of the optimal dual hyperplane restricted to Parseval rows."""
    Y=np.sqrt(c)[:,None]*R
    dual=np.r_[z[:9*(len(R)-1)],np.zeros(9)].reshape(-1,9)
    H=np.einsum("nk,kij->nij",dual,B)
    trace=H.trace(axis1=1,axis2=2).real/3
    T=H-trace[:,None,None]*np.eye(3)
    score=lambda D,K: np.einsum("ni,nij,nj->",D.conj(),K,D).real
    slope=score(Y,T)
    if abs(slope)<1e-8: return None
    def upper(D):
        Q=whiten(D)
        return (v*slope+np.sum(trace*(c-(abs(Q)**2).sum(1))))/score(Q,T)
    sq=0.
    h=1e-5
    for index in np.ndindex(Y.shape):
        for phase in (1,1j):
            d=np.zeros_like(Y); d[index]=phase*h
            sq+=((upper(Y+d)-upper(Y-d))/(2*h))**2
    return float(np.sqrt(sq))

def full(R,c):
    s=fixed(len(R))
    v,sol=s.solve(c[:,None,None]*projectors(R),True)
    status,pr,du,lo,hi=s.last_status
    out=dict(v_true=v,v_true_solver_status=status,v_true_primal_residual=pr,v_true_dual_residual=du,v_true_solver_dual=hi)
    if np.isfinite(v):
        out["local_grad_norm"]=sensitivity(R,c,v,np.asarray(sol.z))
    return out

@lru_cache(None)
def partition():
    return PartitionSDP()

def gurvits(R,c):
    if len(R)!=9: return {}
    d=abs(np.linalg.det(R[TRIPLES]))**2
    from partition_sdp import PARTITIONS
    if np.prod(d[PARTITIONS],axis=1).sum()<1e-20: return {"gurvits_status":"partition_law_undefined"}
    mass=marginals(R)
    S=partition()
    # Nine labels have unit marginal trace in the archive scaling (sum 3I).
    labels=sparse.lil_matrix((9*8,S.n))
    for t,T in enumerate(TRIPLES):
        for k in range(2):
            ids=16*t+8*k+np.arange(8)
            labels[8*T[k]+np.arange(8),ids]=1
            labels[8*T[2]+np.arange(8),ids]=-1
    soc=[]
    for r in R:
        V=np.linalg.qr(np.c_[r,np.eye(3)])[0][:,1:]
        h=V.conj().T@BASIS@V
        soc.append(np.array([h.trace(axis1=1,axis2=2).real,2*h[:,0,1].real,2*h[:,0,1].imag,(h[:,0,0]-h[:,1,1]).real]))
    lab=(sparse.block_diag(soc,format="csr")@labels.tocsr()).tolil()
    lab[::4,-1]=2/3
    A=sparse.vstack([S.A[64:],lab],format="csc")
    rhs=np.r_[(np.repeat(mass,3)[:,None]*pack(np.eye(3)/3)).ravel(),np.zeros(36)]
    cones=S.cones[1:]+[clarabel.SecondOrderConeT(4) for i in R]
    sol=clarabel.DefaultSolver(sparse.csc_matrix((S.n,S.n)),S.q,A,rhs,cones,S.settings).solve()
    def acceptable(sol):
        return str(sol.status) in ("Solved","AlmostSolved") or (str(sol.status)=="InsufficientProgress" and max(sol.r_prim,sol.r_dual,abs(sol.obj_val-sol.obj_val_dual))<2e-5)
    out={"v_gurvits_D1":sol.x[-1] if acceptable(sol) else None,"gurvits_status":str(sol.status)}
    if max(abs(c-1/3))<1e-8 and np.max(abs(projectors(R).sum(0)-3*np.eye(3)))<2e-8:
        try: out["v_gurvits_D1_matrix"]=S.solve(R)["v"]
        except RuntimeError as exc: out["gurvits_matrix_status"]=str(exc)
    return out

def directional(R,c):
    """Centered finite difference with two fresh unrestricted SDP evaluations."""
    Y=np.sqrt(c)[:,None]*R
    rng=np.random.default_rng(1357)
    d=rng.normal(size=Y.shape)+1j*rng.normal(size=Y.shape)
    # Remove normal components; measure in unit real Frobenius length.
    hpart=Y.conj().T@d
    d-=Y@((hpart+hpart.conj().T)/2)
    d/=np.linalg.norm(d)
    h=3e-4
    solver=fixed(len(R))
    vm,vp=[solver.solve(projectors(whiten(Y+t*d))) for t in (-h,h)]
    return dict(local_fd_directional=(vp-vm)/(2*h),local_fd_minus=vm,local_fd_plus=vp)
