"""Floating-point Hessian test at symmetric isotropic games. Only needs NumPy."""
import numpy as np
from itertools import combinations
I=np.eye(3,dtype=complex)
def star(a):return a.conj().swapaxes(-2,-1)
def proj(v):return v[...,None]*v.conj()[...,None,:]
def null(a):
    u,s,v=np.linalg.svd(a,full_matrices=True)
    return v[np.count_nonzero(s>1.e-8):].T
def rk(a):return np.linalg.matrix_rank(a,tol=1.e-8)
D=np.array([np.outer(I[i],I[j]) for i,j in combinations(range(3),2)])
K=np.concatenate((D-star(D),1j*(D+star(D))))/np.sqrt(2)
H=np.concatenate((proj(I),1j*K))
def frames():
    w=np.exp(2j*np.pi/3)
    yield 'Hesse',np.array([np.roll([0,1,-w**j],k) for k in range(3) for j in range(3)])/np.sqrt(2)
    a=(1+np.sqrt(5))/2
    yield 'icosahedron',np.array([np.roll([0,1,a*s],k) for k in range(3) for s in [1,-1]],complex)/np.sqrt(1+a*a)
    yield 'harmonic7',np.exp((2j*np.pi/7)*np.outer(np.arange(7),[1,2,4]))/np.sqrt(3)
    yield 'simplex',np.array([[1,a,b] for a in [1,-1] for b in [1,-1]],complex)/np.sqrt(3)
def setup(r):
    n=len(r)
    J=np.array(list(combinations(range(n),3)))
    de=abs(np.linalg.det(r[J]))**2
    J=J[de>de.max()-1.e-7]
    q,d,m=np.linalg.svd(r[J].transpose(0,2,1))
    U=q@m
    fid=abs(np.einsum('tba,tab->tb',r[J].conj(),U))**2
    assert np.ptp(fid)<1.e-9
    v=(3*fid.mean()-1)/2
    return J,U,v
def povm(r,u,v,A,F,path=False):
    # z and r use row storage for column vectors
    n=len(r)
    x=r*np.sqrt(u)[:,None]
    dz=np.eye(n*3).reshape(-1,n,3)
    dz=np.concatenate((dz,1j*dz))
    dd=np.einsum('ina,nb->iab',dz,x.conj())
    Z=null(np.einsum('lab,iab->li',H.conj(),dd).real)
    z=np.einsum('ji,jna->ina',Z,dz)
    h=v*np.einsum('ina,nab,jnb->ij',z.conj(),A,z,optimize=True).real
    dr=z[:,:,:,None]*x.conj()[None,:,None,:]
    dr=dr+star(dr)
    dr=v*dr+(1-v)/3*np.trace(dr,axis1=-2,axis2=-1)[:,:,None,None]*I
    b=np.einsum('inab,jnab->ij',dr.conj(),F,optimize=True).real/2
    y=np.linalg.pinv(h,rcond=1.e-9)@b
    assert np.linalg.norm(h@y-b)<1.e-7
    if path:return -np.einsum("ji,jna->ina",y,z)
    return b.T@y
def assigned(U,J,A,F):
    x=U.T
    z=(U@K).transpose(0,2,1)
    g=A[J]
    h=np.einsum('ina,nab,jnb->ij',z.conj(),g,z).real
    h+=np.einsum('na,nab,ijbn->ij',x.conj(),g,U@(K[:,None]@K[None,:])).real
    h=(h+h.T)*.5
    assert np.linalg.eigvalsh(h)[0]>1.e-7
    b=np.einsum('ina,jnab,nb->ij',z.conj(),F[:,J],x).real
    return b.T@np.linalg.solve(h,b)
def run(name,r):
    n=len(r)
    J,U,v=setup(r)
    u=np.full(n,3/n)
    A=(I-proj(r))*.5
    Y=u[:,None,None]*(v*proj(r)+(1-v)/3*I)
    R=np.einsum('tbi,tbac->tiac',np.eye(n)[J],proj(U.transpose(0,2,1)))
    print(name, 'v', round(v,9), 'active candidates',len(J), 'first order residual',np.linalg.norm(R.mean(0)-Y))
    if np.linalg.norm(R.mean(0)-Y)>1.e-7:return
    F=np.einsum('in,lab->ilnab',np.eye(n),H).reshape(-1,n,3,3)
    M=np.einsum('tnab,inab->ti',(R-Y).conj(),F,optimize=True).real
    Z=null(np.vstack((M,np.tile(np.eye(9),n))))
    F=np.einsum('ij,inab->jnab',Z,F)
    p=povm(r,u,v,A,F)
    b=np.array([assigned(w,j,A,F) for w,j in zip(U,J)])
    lam,V=np.linalg.eigh(p-b.mean(0))
    print('face dim',rk(M),'mix nullity',len(J)-1-rk(M),'tangents',len(F),'excess spectrum',np.unique(lam.round(8),return_counts=True))
    for j in np.flatnonzero(lam>1.e-7)[-1:]:
        a=V[:,j];d=a@p@a-a@b@a
        print('excess min mean max',d.min(),d.mean(),d.max())
        return np.einsum("j,jna->na",a,povm(r,u,v,A,F,True)),lam[j]
if __name__=='__main__':
    for name,r in frames():run(name,r)
