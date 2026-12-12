"""Numerical dual oracle for bad three-label cost triples. Complex Hermitian matrices."""
import numpy as np
from itertools import combinations,permutations,product
from scipy.sparse import csc_matrix
import clarabel as cl
from numpy.linalg import norm
from functools import lru_cache

@lru_cache(None)
def basis(d):
    M=[]
    M.append(np.eye(d)/np.sqrt(d))
    for j in range(1,d):
        a=np.zeros(d);a[:j]=1;a[j]=-j
        M.append(np.diag(a/norm(a)))
    for i,j in combinations(range(d),2):
        for x in [1,1j]:
            H=np.zeros((d,d),complex);H[i,j]=x/np.sqrt(2);H[j,i]=np.conj(H[i,j])
            M.append(H)
    return np.array(M)
def adj(A):return A.conj().swapaxes(-1,-2)
def herm(A):return (A+adj(A))*.5
def projector(u):return u[...,None]*u.conj()[...,None,:]
def compress(U,H):return adj(U)@H@U
def vec(H):
    return np.einsum('iab,...ab->...i',basis(H.shape[-1]).conj(),H).real
def mat(X):
    return np.einsum('...i,iab->...ab',X,basis(round(np.sqrt(X.shape[-1]))))
def ortho(v):
    return np.linalg.qr(np.column_stack((v,np.eye(3))))[0][:,1:]
def task(V):
    V=V/np.linalg.norm(V,axis=1)[:,None]
    return V,np.array([ortho(u) for u in V])
def vectors(x,y,z,phi):
    # x=|<1|2>|^2, y=|<2|0>|^2, z=|<0|1>|^2.
    if abs(z-1)<1.e-12:
        assert abs(x-y)<1.e-8
        return np.array([[1,0,0],[1,0,0],[np.sqrt(y),np.sqrt(1-y),0]],complex)
    t=(np.sqrt(x)*np.exp(1j*phi)-np.sqrt(y*z))/np.sqrt(1-z)
    d=1-y-abs(t)**2
    if d< -1e-8:raise ValueError((x,y,z,phi,d))
    return np.array([[1.,0.,0.],[np.sqrt(z),np.sqrt(1-z),0.],[np.sqrt(y),t,np.sqrt(max(0,d))]],complex)
th=(1+4*np.cos(np.pi/9))/6
hesse=vectors(.25,.25,.25,np.pi/3)
line=vectors(.25,.25,.25,np.pi)
double=vectors(.25,.25,1,0)
triple=vectors(1,1,1,0)

def pack(H):
    d=H.shape[-1];G=np.concatenate([np.concatenate([H.real,-H.imag],axis=-1),np.concatenate([H.imag,H.real],axis=-1)],axis=-2)
    j,i=np.tril_indices(2*d)
    return G[...,i,j]*np.where(i==j,1,np.sqrt(2))
def solver_params():
    s=cl.DefaultSettings()
    s.verbose=False;s.max_iter=50
    s.tol_gap_abs=1.e-9;s.tol_gap_rel=1.e-9;s.tol_feas=1.e-9
    s.max_threads=1;s.chordal_decomposition_enable=False;s.presolve_enable=False
    return s
class Oracle:
    def __init__(self,V,v=th,binary=True,equaltrace=False):
        self.equaltrace=equaltrace
        self.V,self.U=task(V)
        self.v=v
        self.n=22
        E=np.eye(self.n)
        self.A=mat(E[:,:12].reshape(self.n,3,4))
        self.S=self.A.trace(axis1=-2,axis2=-1).real
        self.B=self.U@self.A@adj(self.U)-(1-v)/3*self.S[:,:,None,None]*np.eye(3)
        common=np.einsum('ji,iab->jab',E[:,12:20],basis(3)[1:])
        L=np.column_stack([E[:,20],E[:,21],-E[:,20]-E[:,21]])
        self.T=self.B+common[:,None,:,:]+L[:,:,None,None]*np.eye(3)
        self.bin=np.stack([self.B[:,i]-self.B[:,j]+v*self.S[:,j,None,None]*np.eye(3)
                           for i,j in permutations(range(3),2)],axis=1)
        self.eq=self.S.sum(axis=1)
        self.nbin=binary
    def make(self):
        parts=[self.A,self.T]+([self.bin] if self.nbin else [])
        A=[self.S.T if self.equaltrace else self.eq[None,:]]
        cones=[cl.ZeroConeT(len(A[0]))]
        for H in parts:
            A.append(-pack(H).reshape((self.n,-1)).T)
            cones.extend([cl.PSDTriangleConeT(2*H.shape[-1]) for _ in range(H.shape[1])])
        k=len(A[0]);A=np.vstack(A);b=np.zeros(len(A));b[:k]=1/k
        self.solver=cl.DefaultSolver(csc_matrix((self.n,self.n)),np.zeros(self.n),csc_matrix(A),b,cones,solver_params())
        return self
    def value(self,Z,loose=False):
        if not hasattr(self,'solver'):self.make()
        q=np.zeros(self.n);q[:12]=-Z.ravel()
        self.solver.update(q=q);r=self.solver.solve()
        if 'Infeasible' in str(r.status):return None
        x=np.array(r.x)
        if str(r.status) not in ('Solved','AlmostSolved'):
            if not loose and self.residual(x)>1.e-6:return None
        if abs(self.eq@x-1)>1.e-3:return None
        return -q@x,x
    def residual(self,x):
        err = np.max(np.abs(x@self.S-1/3)) if self.equaltrace else 0
        return max([err,abs(x@self.eq-1)]+[-np.min(np.linalg.eigvalsh(np.tensordot(x,H,axes=1))) for H in [self.A,self.T]+([self.bin] if self.nbin else [])])
    def fixed(self,X):
        # maximize the minimum balanced total per unit trace, over label probabilities
        X=X.reshape(3,4)
        assert np.allclose(X[:,0],1/np.sqrt(2))
        conversion=np.zeros((14,22))
        for i in range(3):conversion[i,i*4:i*4+4]=X[i]
        conversion[3:13,12:]=np.eye(10)
        C=np.tensordot(conversion,self.T,axes=1)
        C[-1]=-np.eye(3)
        A=np.vstack([conversion@self.eq,-np.eye(14)[:3],-pack(C).reshape((14,-1)).T])
        b=np.zeros(len(A));b[0]=1;q=np.zeros(14);q[-1]=-1
        cones=[cl.ZeroConeT(1),cl.NonnegativeConeT(3)]+[cl.PSDTriangleConeT(6) for _ in range(3)]
        prob=cl.DefaultSolver(csc_matrix((14,14)),q,csc_matrix(A),b,cones,solver_params())
        r=prob.solve()
        return r.x[-1]*3,np.array(r.x[:3])
if __name__=='__main__':
    from time import perf_counter as clock
    I=np.tile(vec(np.eye(2)),(3,1))
    for V in [hesse,line,double,triple,np.eye(3),vectors(1/3,0,0,0)]:
        a=Oracle(V)
        p=a.value(I)
        print(None if p is None else (p[0],a.residual(p[1])),a.fixed(I/2))
    ts=clock()
    for i in range(300):p=a.value(np.random.standard_normal((3,4)))
    print('300 arbitrary objectives',clock()-ts)
