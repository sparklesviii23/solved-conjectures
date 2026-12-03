"""Independent fixed-geometry SOCP for the full single-rotation rule on the repeated-label residual."""
from itertools import combinations, permutations
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse
import clarabel

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'qutrit-seven-ray-universal-075'
sys.path.insert(0,str(HERE.parent/'qutrit-dual-game-k7'))
from lock import Lock

T = np.array(list(combinations(range(7), 3)))
IJ = np.array(list(permutations(range(7), 2)))
P = np.array([np.eye(2), [[0,1],[1,0]], [[0,-1j],[1j,0]], [[1,0],[0,-1]]], complex)
I3 = np.eye(3)
def unpack(r):
    return np.array(r[0])+1j*np.array(r[1])

def planes(r):
    return np.linalg.qr(np.concatenate([r[...,None],np.broadcast_to(I3,(len(r),3,3))],axis=2))[0][:,:,1:]

def starts(r):
    """Make orthonormal bases from the triple polar and anchored plane polar factors."""
    rt = r[T]
    a, _, b = np.linalg.svd(rt.transpose(0,2,1))
    result = [a @ b]
    V = planes(r)
    for k in range(3):
        others = [(k+1)%3, (k+2)%3]
        W = V[T[:,k]]
        A = W.conj().transpose(0,2,1) @ rt[:,others].transpose(0,2,1)
        A = A / np.maximum(1e-14,np.linalg.norm(A,axis=1,keepdims=True))
        a, _, b = np.linalg.svd(A)
        U = np.empty_like(result[0])
        U[:,:,k] = rt[:,k]
        U[:,:,others] = W @ a @ b
        result.append(U)
    return np.stack(result,axis=1)

def features(r, V=None):
    U = starts(r)
    if V is None:
        V = planes(r)
    B = np.einsum('iab,pbc,idc->ipad',V,P,V.conj(),optimize=True)
    bt = np.einsum('tkda,tpqde,tkef->tkpqaf',U.conj(),B[T],U,optimize=True)
    feat = np.zeros((len(T),4,3,4,7,4))
    t = np.arange(len(T))
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3
        for label in range(3):
            m=bt[:,:,label]
            X=feat[t,:,k,:,T[:,label],:]
            X[:, :, 0, 0]=1/6
            if label==k: X[:,:,0]-=m[:,:,:,k,k].real
            else:
                X[:,:,0]-=(m[:,:,:,i,i]+m[:,:,:,j,j]).real/2
                sg=1 if label==i else -1
                X[:,:,1]=sg*m[:,:,:,i,j].real
                X[:,:,2]=sg*m[:,:,:,i,j].imag
                X[:,:,3]=sg*(m[:,:,:,i,i]-m[:,:,:,j,j]).real/2
            feat[t,:,k,:,T[:,label],:]=X
    return feat.reshape(-1,4,28),B,U

def payoffs(cost,B,U):
    """Fresh reconstruction from complex Hermitian matrices and a separate 2x2 eigensolve."""
    Y=np.einsum('ip,ipab->iab',cost,B)
    s=np.trace(Y,axis1=-2,axis2=-1).real
    ii,jj=IJ.T
    dv,du=np.linalg.eigh(Y[ii]-Y[jj])
    rz=(2*s[ii]+s[jj])/12-s[ii]+dv[:,-1]
    direct=[]
    for k in range(3):
        i,j=(k+1)%3,(k+2)%3
        W=U[:,:,:,[i,j]]; w=U[:,:,:,k]
        term=np.einsum('tkd,tde,tke->tk',w.conj(),Y[T[:,k]],w).real
        a=W.conj().swapaxes(-2,-1)@Y[T[:,i],None]@W
        b=W.conj().swapaxes(-2,-1)@Y[T[:,j],None]@W
        low=np.linalg.eigvalsh(a-b)[...,0]
        direct.append(s[T].sum(axis=1)[:,None]/12-term-np.trace(b,axis1=-2,axis2=-1).real-low)
    return np.stack(direct,axis=-1),rz,du[:,:,-1]

def core(F):
    # Form s=b-Ax. x=(7 Pauli tuples, payoff upper bound).
    norm=np.zeros((1,29));norm[0,0:28:4]=2
    pos=np.c_[-np.eye(28),np.zeros(28)]
    coeff=np.zeros((len(F),4,29))
    coeff[:,:,0:28]=-F
    coeff[:,0,:28]=F[:,0]
    coeff[:,0,28]=-1
    return np.vstack([norm,pos,coeff.reshape(-1,29)]),[clarabel.ZeroConeT(1)]+[clarabel.SecondOrderConeT(4)]*(7+len(F))

def solve(r, strict=0):
    F,B,U=features(r)
    base,cones=core(F)
    q=np.zeros(29);q[-1]=1
    settings=clarabel.DefaultSettings(); settings.verbose=False
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=2e-9
    cuts=[]; seen=set()
    for iteration in range(100):
        A=sparse.csc_matrix(np.vstack([base,*cuts]))
        b=np.zeros(A.shape[0]); b[0]=1
        tail=[clarabel.NonnegativeConeT(len(cuts))] if cuts else []
        if cuts:b[-len(cuts):]=-strict
        so=clarabel.DefaultSolver(sparse.csc_matrix((29,29)),q,A,b,cones+tail,settings).solve()
        assert str(so.status) in ('Solved','AlmostSolved'),so.status
        y=np.array(so.x[:28]).reshape(7,4)
        vals=F@y.ravel();gv=np.max(vals[:,0]+np.linalg.norm(vals[:,1:],axis=-1))
        direct,reps,vec=payoffs(y,B,U)
        assert abs(gv-direct.max())<3e-10
        assert np.min(y[:,0]-np.linalg.norm(y[:,1:],axis=1))>-2e-8
        if reps.max()+strict<=5e-8: break
        for index in np.where(reps+strict>1e-8)[0]:
            i,j=IJ[index]; v=vec[index]
            extra=np.zeros((7,4))
            extra[i,0]=-5/3; extra[j,0]=1/6
            extra[i]+=np.einsum('d,pde,e->p',v.conj(),B[i],v).real
            extra[j]-=np.einsum('d,pde,e->p',v.conj(),B[j],v).real
            key=np.round(extra,12).tobytes()
            if key not in seen:cuts.append(np.r_[extra.ravel(),0]);seen.add(key)
    else: raise RuntimeError('unfinished repeat cuts')
    # Make the archived cost strictly feasible. Equal isotropic cost assigns s_i=1/7.
    y[:,0]=np.maximum(y[:,0],np.linalg.norm(y[:,1:],axis=1));y/=2*y[:,0].sum()
    _,rz,_=payoffs(y,B,U)
    uniform=np.zeros((7,4));uniform[:,0]=1/14
    _,ru,_=payoffs(uniform,B,U)
    if (rz>-strict-1e-9).any():
        # Convexity controls every repeated-label score with the same mixture.
        mask=rz>-strict-1e-9
        alpha=np.max((rz[mask]+strict+1e-9)/(rz[mask]-ru[mask]))
        assert 0<alpha<1
        y=(1-alpha)*y+alpha*uniform
    gv,rz,_=payoffs(y,B,U)
    assert rz.max() < -strict and abs(gv.max()-so.obj_val)<5e-7
    z=np.array(so.z)[29:29+4*len(F)].reshape(-1,4)
    return dict(cost=y.tolist(),rotation=float(gv.max()),repeat=float(rz.max()),solver_lower=float(so.obj_val_dual),
                status=str(so.status),cuts=len(cuts),active=np.unravel_index(gv.argmax(),gv.shape).__repr__()), -z*np.array([-1,1,1,1])

def check(case, unrestricted=False):
    r=unpack(case['r']); w=np.array(case['weights']); assert np.min(w)>-1e-10 and abs(w.sum()-1)<5e-7
    assert np.max(np.abs(np.linalg.norm(r,axis=1)-1))<2e-9
    ev=np.linalg.eigvalsh(np.einsum('i,ij,ik->jk',w,r,r.conj()))
    assert ev[-1]<=(2+5e-7)*ev[0]
    result=solve(r)[0];result.update(name=case['name'],witness_condition=float(ev[-1]/ev[0]))
    if unrestricted:result['unrestricted']=Lock(7).best(r,.70,1.,19)[0]
    return result

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('input',type=Path);parser.add_argument('output',type=Path)
    parser.add_argument('--unrestricted',action='store_true');args=parser.parse_args()
    cases=json.loads(args.input.read_text());out=[]
    for c in cases:
        out.append(check(c,args.unrestricted))
        print(c['name'],out[-1]['rotation'],out[-1]['repeat'],flush=True)
        args.output.write_text(json.dumps(out))
