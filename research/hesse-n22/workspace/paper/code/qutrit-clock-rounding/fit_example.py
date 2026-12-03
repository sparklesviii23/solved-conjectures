"""One finite LP for a direct nine-output simulator on the stated physical frame."""
import numpy as np
from scipy.linalg import schur
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from itertools import combinations
import json
from pathlib import Path
from concrete import frame
from test_clock import OMEGA

def coords(p):
    return list(p.diagonal().real)+[z for i,j in combinations(range(3),2) for z in (p[i,j].real,p[i,j].imag/np.sqrt(3))]

def bases(x):
    P=x[:,:,None]*x[:,None,:].conj()
    for i,j,k in combinations(range(len(x)),3):
        h=P[i]+OMEGA*P[j]+OMEGA**2*P[k]
        u,_,v=np.linalg.svd(h)
        yield schur(u@v,output='complex')[1]

def fit(x=None, save=True):
    if x is None:
        x=frame()
    us=list(bases(x))
    n,nbase=len(x),len(us)
    # For each basis and column, store the marginal mass of each output.
    width=3*n
    entries=[];rhs=[]
    def row(items,b):
        entries.extend((len(rhs),i,v) for i,v in items);rhs.append(b)
    for k in range(nbase):
        for l in (1,2): row([(k*width+l*n+i,1) for i in range(n)]+[(k*width+i,-1) for i in range(n)],0)
    row([(k*width+i,1) for k in range(nbase) for i in range(n)],1)
    idx=nbase*width
    diag=np.array(coords(np.eye(3)/9))
    arrays=np.array([[coords(np.outer(u[:,l],u[:,l].conj())) for l in range(3)] for u in us])
    for i in range(n-1):
        tar=np.array(coords(np.outer(x[i],x[i].conj())/3))-diag
        for j in range(9):
            row([(k*width+l*n+i,arrays[k,l,j]) for k in range(nbase) for l in range(3)]+[(idx,-tar[j])],diag[j])
    ii,jj,vv=zip(*entries)
    constraint=coo_matrix((vv,(ii,jj)),shape=(len(rhs),idx+1)).tocsr()
    sol=linprog(np.r_[np.zeros(idx),-1],A_eq=constraint,b_eq=rhs,bounds=(0,1),method='highs')
    assert sol.success
    print('LP visibility proposal',sol.x[-1])
    if not save:
        return sol.x[-1]
    active=[]
    for u,wt in zip(us,sol.x[:-1].reshape(nbase,3,n)):
        if wt[0].sum()<1e-9:continue
        matrix=[[[round(z.real*10**7),round(z.imag/np.sqrt(3)*10**7)] for z in r] for r in u.T[:2]]
        active.append(dict(vectors=matrix,weights=np.rint(wt*10**10).astype(int).tolist()))
    Path(__file__).with_name('clock-bases.json').write_text(json.dumps(active,separators=(',',':'))+'\n')
    print('active bases',len(active))
if __name__=='__main__':fit()
