# (c) 2026 Vlad-Andrei Pomirleanu
"""Sparse pair contractions. Vlad-Andrei Pomirleanu."""
import torch as t

def chol_inv(A):
    if A.is_cuda:
        from .small import solve
        return solve(A)
    L=t.linalg.cholesky_ex(A).L
    return t.linalg.solve_triangular(L,t.eye(A.shape[-1],device=A.device).expand_as(A),upper=False)

def spd_inverse(A):
    B=chol_inv(A)
    return B.mT@B

def sym_eig(A,sweeps=9):
    """Round-robin Jacobi rotations with the reference sign convention."""
    if A.is_cuda:
        from .small import solve
        return solve(A,sweeps)
    n=A.shape[-1]
    assert n%2==0
    A=A.clone()
    V=t.eye(n,dtype=A.dtype,device=A.device)
    j=t.arange(n//2,device=A.device)
    rounds=[]
    for r in range(n-1):
        a=t.where(j==0,0,1+(j-1+r)%(n-1))
        b=1+(n-2-j+r)%(n-1)
        rounds.append((t.minimum(a,b),t.maximum(a,b)))
    for _ in range(sweeps):
        for p,q in rounds:
            h=A[p,q]
            active=h.abs()>1e-30
            theta=(A[q,q]-A[p,p])/(2*t.where(active,h,1.))
            tau=t.where(theta>=0,1.,-1.)/(theta.abs()+t.sqrt(1+theta.square()))
            tau=t.where(active,tau,0.)
            c=t.rsqrt(1+tau.square())
            s=tau*c
            for M in (A,V,A.T):
                x,y=M[:,p],M[:,q]
                M[:,p]=c*x-s*y
                M[:,q]=s*x+c*y
    w=A.diagonal()
    order=t.argsort(-w)
    return w[order],V[:,order]

def orthonormal(Y):
    for _ in range(2):
        Y=Y*t.rsqrt((Y*Y).sum(0,keepdim=True)+1e-30)
        Y=Y@chol_inv((Y.T@Y)[None])[0].T
    return Y

def edge_dot(U,V,nbr,rev,valid):
    return t.cat([(U[:,i:i+256,None,:]@V[:,n].mT).squeeze(-2) for i,n in enumerate_chunks(nbr)],1)*valid

def enumerate_chunks(nbr):
    for i in range(0,len(nbr),256):
        yield i,nbr[i:i+256]

def sparse_lowrank(S,V,nbr,rev,valid):
    return t.cat([((S[:,i:i+256]*valid[i:i+256]).unsqueeze(-2)@V[:,n]).squeeze(-2) for i,n in enumerate_chunks(nbr)],1)

def tri_dot(Sa,Sb,nbr,rev,valid,ta,tb,tv,slot,inc):
    parts=[]
    for i,n in enumerate_chunks(nbr):
        sl=slice(i,i+len(n))
        rows=t.arange(i,i+len(n),device=n.device)[:,None,None]
        parts.append((Sa[:,rows,ta[sl]]*Sb[:,n[...,None],tb[sl].clamp_min(0)]*tv[sl]).sum(-1))
    return t.cat(parts,1)

def edge_transpose(E,nbr,rev,valid):
    return E[nbr,rev]*valid
