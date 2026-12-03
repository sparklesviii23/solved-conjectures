"""Fixed-frame SOCP diagnostic for the joint signed STAR, pair and planting scores."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,sys
import numpy as np
import cvxpy as cp
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parents[1]/'qutrit-075/verify_qutrit_075.pyz')]
from pairs import polynomials

def solve(path,v=.715):
    data=json.loads(path.read_text())
    rays=np.array(data['rays'])
    rays=rays[:,:,0]+1j*rays[:,:,1]
    rays/=np.linalg.norm(rays,axis=1)[:,None]
    P=np.einsum('ik,il->ikl',rays,rays.conj())
    x=np.clip(np.real(np.einsum('ikl,jlk->ij',P,P)),0,1)
    w=np.linalg.solve(x,np.ones(9))/3
    assert w.min()>0 and np.linalg.norm(np.einsum('i,ijk->jk',3*w,P)-np.eye(3))<1e-8
    raw,same,bx,by,U,V=polynomials(F(str(v)))
    coeff=lambda poly:np.polynomial.polynomial.polyval(x,np.array(poly,float))
    bx,by,U,V=[coeff(poly) for poly in (bx,by,U,V)]
    tr=cp.Variable(9);q=cp.Variable((9,3));bound=cp.Variable()
    cones=[tr>=0,cp.sum(cp.multiply(w,tr))==1]
    costs=[]; operators=[]
    for i in range(9):
        _,vec=np.linalg.eigh(P[i])
        H=vec[:,:2]
        sigma=[np.array([[1,0],[0,-1]]),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]])]
        ops=[H@h@H.conj().T/2 for h in [np.eye(2),*sigma]]
        yy=np.array([np.einsum('kl,jlk->j',op,P).real for op in ops])
        operators.append(sum(ops[k]*c for k,c in enumerate([tr[i],q[i,0],q[i,1],q[i,2]])))
        costs.append(cp.hstack([tr[i],q[i,:]])@yy)
        cones+=[cp.norm(q[i,:])<=tr[i]]
    a=cp.vstack(costs)
    D=tr[:,None]@np.ones((1,9))
    mask=1-np.eye(9)
    weights=3*mask*w[:,None]*w[None,:]
    star=float(raw)-v+3*v*float(same)*(w**3@tr)
    star+=cp.sum(cp.multiply(weights*(w[None,:]*U+w[:,None]*V),D))
    star+=cp.sum(cp.multiply(weights*(w[None,:]*by-w[:,None]*bx),a))
    alpha=(1-v)/3;beta=(1-.81649)/2
    # Accepting/rejecting these sums at a floating-point solution has no proof status.
    aa=cp.reshape(cp.multiply(np.sqrt(1-x),a+a.T),(81,),order='C')
    bb=cp.reshape(cp.multiply(np.sqrt(x),a-a.T),(81,),order='C')
    disc=cp.reshape(cp.norm(cp.vstack([aa,bb]),axis=0),(9,9),order='C')
    pair=alpha*tr+(.5*alpha*cp.multiply(1-x,D.T)-(a+a.T-disc)/4)@(3*w)
    default=cp.max((alpha-.5)*D.T+a.T/2,axis=1)
    switch=(alpha-beta)*cp.multiply(1-x,D-D.T)-.81649*a+cp.multiply((1-beta)*x-beta,a.T)
    plant=alpha*tr+((alpha-beta)*cp.multiply(1-x,D.T)+cp.multiply(beta-(1-beta)*x,a.T)+cp.pos(switch))@(3*w)
    selectors=cp.Parameter(9,nonneg=True)
    lower=cp.Variable(nonneg=True)
    un=2*alpha-v*lower/3-cp.sum(cp.multiply(3*w[:,None]*w[None,:],a+a.T-disc))/4
    cones.extend([bound>=.96*star+.03*cp.max(pair+default)+.005*cp.max(plant)+.005*un,
                  tr>=lower,selectors@tr==lower,lower>=.325,lower<=.655])
    for i in range(9):
        for j in range(9):
            if i!=j:
                cones.append((tr[i]-alpha*(2*tr[i]+tr[j])-.0005)*np.eye(3)+operators[j]-operators[i]>>0)
    prob=cp.Problem(cp.Minimize(bound),cones)
    best=None
    for m in [None]:
        for k in range(9):
            selectors.value=np.eye(9)[k]
            prob.solve(solver='CLARABEL')
            if prob.status!='optimal':continue
            row=(float(bound.value),k,float(lower.value))
            if best is None or row<best:
                best=row
                if row[0]<0:
                    out=dict(source=str(path),rays=data['rays'],weights=w.tolist(),m=row[2],obj=row[0],A=[np.stack((op.value.real,op.value.imag),-1).tolist() for op in operators])
                    (HERE/(path.stem+'_scout.json')).write_text(json.dumps(out))
    print(path.name,'best sampled min-trace slice',best,flush=True)

if __name__=='__main__':
    for z in ['free-mass-cover/fixedframe/gram/deleted_tuple','free-mass-cover/fixedframe/gram/reweighted_tuple',
              'qutrit-075-direct/fixture/belt','qutrit-075-direct/fixture/heterogeneous']:
        solve(HERE.parents[1]/(z+'.json'))
