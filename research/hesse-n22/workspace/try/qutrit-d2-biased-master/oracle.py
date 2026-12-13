"""Independent per-triple relaxations and exact-in-principle sum games. Floating point only."""
from volume import *
from phases import phase
from hunt import pack,polar as isometry,minimize
from pathlib import Path
from functools import lru_cache
import sys
vh=(1+4*np.cos(np.pi/9))/6
ah=(1-vh)/3
def offplane():
    _,V,u=next(known())
    V=np.vstack([V,V[-1]])
    E=I[:,2];F=P(E);L=I-F
    A=np.stack([L-P(x)+.2*F for x in V[:4]]+[.12*L,.12*L])
    eps=1.e-5
    for j in range(2):
        x=V[j]
        U=I+(np.sqrt(1-eps**2)-1)*(P(x)+F)+eps*(np.outer(E,x.conj())-np.outer(x,E.conj()))
        for i in [j,j+4]:V[i]=U@V[i];A[i]=U@A[i]@star(U)
    return V,np.full(6,.5),A
def frames():
    yield from known()
    for t in [.015,.075,.17,np.pi/9]:
        yield 'phase'+str(round(t,5)),phase(t),np.full(9,1./3)
    r,u,A=offplane()
    yield 'offplane',r,u
def moments(r,u,power):
    J=triples(len(r))
    D=abs(np.linalg.det(r[J]))**2
    raw=6*np.prod(u[J]/3,axis=1)*D**power
    idx=raw>1.e-17
    return J[idx],D[idx],raw[idx]
def solver(tol):
    s=cl.DefaultSettings();s.verbose=False;s.max_threads=1
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=tol
    s.max_iter=120
    return s
def decode(Z):
    Z=np.asarray(Z).reshape(-1,21)
    W=np.zeros((len(Z),6,6))
    W[:,idx[0],idx[1]]=Z/scale
    W[:,idx[1],idx[0]]=Z/scale
    return (W[:,:3,:3]+W[:,3:,3:])+1j*(W[:,3:,:3]-W[:,:3,3:])
class Local:
    """M uses max over three simplex weights. S fixes those weights."""
    def __init__(self,maxcol,tol):
        self.m=maxcol
        n=14 if maxcol else 11
        o=4 if maxcol else 0
        self.o=o
        self.A=np.zeros((63+o,n))
        self.A[o:,:8]=np.tile(psd(H).T,(3,1))
        self.A[o:,8:11]=np.kron(np.eye(3),psd(I)[:,None])
        self.b=np.zeros(63+o)
        self.L=np.zeros((63+o,n))
        C=[]
        if maxcol:
            self.A[0,11:]=1.;self.b[0]=1
            self.A[1:4,11:]=-I.real
            for i in range(3):self.A[4+21*i:4+21*(i+1),11+i]=-1.
            C=[cl.ZeroConeT(1),cl.NonnegativeConeT(3)]
        C+=[cl.PSDTriangleConeT(6)]*3
        self.mask=sp.csc_matrix(self.A)
        self.ii=self.mask.indices
        self.jj=np.repeat(np.arange(n),np.diff(self.mask.indptr))
        self.Q=cl.DefaultSolver(sp.csc_matrix((n,n)),np.r_[np.zeros(8),-np.ones(3),np.zeros(n-11)],self.mask,self.b,C,solver(tol))
    def eval(self,A,w=None):
        Z=psd(A)
        if self.m:
            for i in range(3):self.A[4+21*i:4+21*(i+1),11+i]=-Z[i]
            self.Q.update(A=self.A[self.ii,self.jj])
        else:self.Q.update(b=(Z*w[:,None]).ravel())
        sol=self.Q.solve()
        if 'Solved' not in str(sol.status) and max(sol.r_prim,sol.r_dual,abs(sol.obj_val-sol.obj_val_dual))>2.e-6:
            raise ArithmeticError((str(sol.status),sol.r_prim,sol.r_dual,sol.obj_val,sol.obj_val_dual))
        R=decode(sol.z[self.o:])
        if self.m:w=np.array(sol.x)[11:]
        val=-sol.obj_val
        return val,w,R
@lru_cache(None)
def instance(m,tol):return Local(m,tol)
def values(r,u,A,s,mode='M',power=2,tol=1.e-9,detail=False):
    J,D,raw=moments(r,u,power)
    M=mode=='M'
    op=instance(M,tol)
    z=[];W=[];R=[]
    if s is None:s=np.ones(len(u))
    S=s[J].sum(1)
    for T,a in zip(J,S):
        v,w,B=op.eval(A[T],s[T]/a)
        z.append(v);W.append(w);R.append(B)
    z=np.array(z);W=np.stack(W);R=np.stack(R)
    w=raw*S if mode=='E' else raw
    p=w/w.sum()
    score=p@z-ah
    if detail:return score,(J,D,raw,z,W,R,S,p)
    return score
def summary(A,T):
    J,D,raw,z,W,R,S,p=T
    e=np.linalg.eigvalsh(R)
    valid=np.einsum("tijk,tikj->ti",A[J],R).real
    return np.max(abs(W.sum(1)-1)),e.min(),e[:,:,1].max(),np.max(np.abs(R.sum(1)-I)),np.max(np.abs((valid*W).sum(1)-z)),p@np.max(valid,axis=1)-ah
def check():
    rng=np.random.default_rng(413)
    for name,r,u in frames():
        assert np.linalg.norm(r.T@(u[:,None]*r.conj())-I)<1.e-12
        if name=='offplane':
            A=offplane()[2];s=np.trace(A,axis1=-2,axis2=-1).real;A=A/s[:,None,None]
            print('offplane source',[(mode,values(r,u,A,s,mode))for mode in ('M','N','E')])
        for kind in ['iso','random','stress']:
            B=pieces(r)
            if kind=='iso':A=B[:,0];s=np.ones(len(r))
            if kind=='random':
                A=B[:,0]+.93*np.einsum('ijkm,ij->ikm',B[:,1:],normalize(rng.normal(size=(len(r),3))))
                s=np.exp(rng.normal(size=len(u)))
            if kind=='stress':
                v,A,_,_=stress(r,u,probs(r,u,2))
                s=A.trace(axis1=-2,axis2=-1).real;A=A/s[:,None,None]
            a,T=values(r,u,A,s,'M',detail=True)
            b=values(r,u,A,s,'N')
            e=values(r,u,A,s,'E')
            if kind=='stress':assert abs(e-(vh-v)/3)<2.e-6
            assert b<=a+2.e-6
            print(name,kind,'M,N,E',np.round([a,b,e],10),'M residuals',np.round(summary(A,T),9),flush=True)
if __name__=="__main__":check()
