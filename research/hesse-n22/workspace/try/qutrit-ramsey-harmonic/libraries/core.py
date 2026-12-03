import numpy as np
from itertools import combinations
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
W=np.exp(2j*np.pi/3)
def hvec(M):
    # real coords of Hermitian 3x3 (9)
    iu=np.triu_indices(3,1)
    return np.concatenate([M.diagonal().real, np.sqrt(2)*M[iu].real, np.sqrt(2)*M[iu].imag])
def clock_basis(P,i,j,k):
    C=P[i]+W**2*P[j]+W*P[k]
    u,s,vh=np.linalg.svd(C)
    U=u@vh
    ev,V=np.linalg.eig(U)
    # orthonormalize
    Q,_=np.linalg.qr(V)
    gap=min(abs(ev[0]-ev[1]),abs(ev[0]-ev[2]),abs(ev[1]-ev[2]))
    return Q,s[-1],gap
def vis(bases,P,want_dual=False):
    """bases: list of 3x3 unitaries (columns). P: 9 projectors. max v."""
    nb=len(bases); n=len(P); d=P[0].shape[0]
    nv=nb*d*n+nb+1  # x[b,c,i], p_b, v
    rows=[];cols=[];vals=[];beq=[]
    r=0
    def X(b,c,i): return (b*d+c)*n+i
    # sum_i x[b,c,i]-p_b=0
    for b in range(nb):
        for c in range(d):
            for i in range(n):
                rows.append(r);cols.append(X(b,c,i));vals.append(1.)
            rows.append(r);cols.append(nb*d*n+b);vals.append(-1.);beq.append(0.);r+=1
    for b in range(nb):
        rows.append(r);cols.append(nb*d*n+b);vals.append(1.)
    beq.append(1.);r+=1
    Qv=[[hvec(np.outer(B[:,c],B[:,c].conj())) for c in range(d)] for B in bases]
    I=np.eye(d)
    for i in range(n-1):
        dirv=hvec(P[i]/3-I/9); u0=hvec(I/9)
        for k in range(9):
            for b in range(nb):
                for c in range(d):
                    q=Qv[b][c][k]
                    if abs(q)>1e-14:
                        rows.append(r);cols.append(X(b,c,i));vals.append(q)
            rows.append(r);cols.append(nv-1);vals.append(-dirv[k]);beq.append(u0[k]);r+=1
    from scipy.sparse import coo_matrix
    A=coo_matrix((vals,(rows,cols)),shape=(r,nv)).tocsr()
    c=np.zeros(nv);c[-1]=-1
    bounds=[(0,None)]*(nv-1)+[(None,None)]
    res=linprog(c,A_eq=A,b_eq=beq,bounds=bounds,method='highs')
    if res.status!=0: return (np.nan,None) if want_dual else np.nan
    return (res.x[-1],res) if want_dual else res.x[-1]
def projs(rays):
    rays=rays/np.linalg.norm(rays,axis=1,keepdims=True)
    return np.array([np.outer(r,r.conj()) for r in rays])
def full_vis(rays,dettol=1e-9,info=False):
    P=projs(rays)
    B=[];ms=1;mg=9
    for t in combinations(range(len(P)),3):
        Q,s,g=clock_basis(P,*t)
        if s>dettol:
            B.append(Q);ms=min(ms,s);mg=min(mg,g)
    v=vis(B,P)
    return (v,len(B),ms,mg) if info else v
