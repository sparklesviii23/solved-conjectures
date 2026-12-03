"""Exact conic formulation on the six-plane-ray plus tripled-axis stratum."""
import itertools
import numpy as np
import cvxpy as cp

EDGES = list(itertools.combinations(range(6), 2))
INC = np.zeros((6,30))
for k,(i,j) in enumerate(EDGES):
    INC[i,2*k]=INC[j,2*k+1]=1
MATCH = np.array([x for x in itertools.combinations(range(15),3)
                  if len({i for k in x for i in EDGES[k]})==6])
HITS=np.zeros((15,len(MATCH)))
for j, row in enumerate(MATCH):
    HITS[row,j]=1

def weights(bloch, alpha):
    d=np.array([(1-bloch[i]@bloch[j])/2 for i,j in EDGES]).clip(0)
    vol=np.prod(d[MATCH],axis=1)**alpha
    return HITS@(vol/vol.sum())

def cone(adaptive):
    rays=cp.Parameter((6,3))
    given=cp.Parameter(15,nonneg=True)
    t=cp.Variable(30)
    b=cp.Variable((30,3))
    v=cp.Variable()
    p=cp.Variable(15,nonneg=True)
    m=HITS@p if adaptive else given
    idx=np.repeat(np.arange(15),2)
    spare=2*m-t[::2]-t[1::2]
    cs=[cp.norm(b,axis=1)<=t,t<=m[idx],
        cp.norm(b[::2]+b[1::2],axis=1)<=spare,spare<=m,
        INC@t==(2+v)/3,INC@b==v*rays]
    if adaptive: cs.append(cp.sum(p)==1)
    model=cp.Problem(cp.Maximize(v),cs)
    def solve(n,alpha=1):
        rays.value=n;given.value=weights(n,alpha)
        v0=model.solve(solver='CLARABEL',tol_gap_abs=2e-9,tol_feas=2e-9,tol_gap_rel=2e-9)
        return v0
    return solve

def sym(c,phi):
    return np.array([[np.sqrt(1-c*c),0,c]]*2+[[-np.sqrt(1-c*c),0,c]]*2+
                    [[s*np.sqrt(1-4*c*c)*np.cos(phi),s*np.sqrt(1-4*c*c)*np.sin(phi),-2*c] for s in (1,-1)])

if __name__=='__main__':
    from scipy.optimize import differential_evolution
    solve=cone(False)
    for c in (0,.12,.21,.3,.4,.5):
        n=sym(c,np.pi/2);print(c,solve(n),flush=True)
    opt=differential_evolution(lambda x: solve(sym(*x)),[(0,.5),(0,np.pi/2)],popsize=8,maxiter=15,tol=1e-8,seed=1)
    print(opt.fun,opt.x,flush=True)
