"""Theorem 3(c): largest acceleration of a light ship at first order in m, with stresses as large as the density.
Unknowns: density on rings, conserved static stress (automatic from potentials). The active density rho + tr T must
give a uniform field in the cabin. Modes: no stress / DEC and SEC / DEC only (DEC by a sufficient test)."""
import numpy as np, scipy.sparse as sp, sys
from scipy.optimize import linprog
from numpy.polynomial.legendre import legvander,leggauss
def run(mode,edges,nc=40,L=24,Ls=8):
    c,_=leggauss(nc);c=np.r_[-1,c,1];s=np.sqrt(1-c*c)
    P=legvander(c,L); dP=np.zeros_like(P) # dP_l/dtheta=-sin P_l'
    for l in range(1,L+1):
        with np.errstate(divide='ignore',invalid='ignore'):
            v=-(l*(P[:,l-1]-c*P[:,l]))/s
        v[0]=v[-1]=0;dP[:,l]=v
    N=len(edges)-1;rm=(edges[1:]+edges[:-1])/2;dr=np.diff(edges);J=len(c)
    # vars: rho[i,j] (N*J) ; E0[i]; C_l[node 1..N-1], l=1..Ls
    nr=N*J;nE=N;nC=(N-1)*Ls;nv=nr+nE+nC
    iC=lambda l,k:nr+nE+(l-1)*(N-1)+(k-1)
    def modes():
        # linear maps (N x nv) for B_l,C_l,E_l at midpoints
        out=[];ends=[]
        E=sp.lil_matrix((N,nv));B=sp.lil_matrix((N,nv));C=sp.lil_matrix((N,nv))
        for i in range(N):E[i,nr+i]=1
        # (r^2 B)'=2 r E
        for i in range(N):
            for k in range(i):B[i,nr+k]=2*rm[k]*dr[k]/rm[i]**2
            B[i,nr+i]=rm[i]*dr[i]/rm[i]**2
        e=np.zeros(nv);e[nr:nr+N]=2*rm*dr;ends.append(e)
        out.append((B.tocsr(),C.tocsr(),E.tocsr()))
        for l in range(1,Ls+1):
            C=sp.lil_matrix((N,nv));dC=sp.lil_matrix((N,nv))
            for i in range(N):
                for k,sg in((i,-1),(i+1,1)):
                    if 1<=k<=N-1:C[i,iC(l,k)]=.5;dC[i,iC(l,k)]=sg/dr[i]
            C=C.tocsr();dC=dC.tocsr()
            E=-(sp.diags(rm)@dC+3*C)
            I=sp.lil_matrix((N,N))
            for i in range(N):
                for k in range(i):I[i,k]=rm[k]*dr[k]
                I[i,i]=rm[i]*dr[i]/2
            f=l*(l+1)-2
            B=-2*C+f*sp.diags(1/rm**2)@(I.tocsr()@C)
            ends.append(f*np.asarray(sp.csr_matrix(rm*dr)@C.todense()).ravel() if f else None)
            out.append((B,C,E))
        return out,[x for x in ends if x is not None]
    md,ends=modes()
    lift=lambda which,ang:sum(sp.kron(md[l][which],sp.csr_matrix(ang[:,l:l+1])) for l in range(Ls+1))
    # order rho index i*J+j : kron(N row, J)
    Trr=lift(0,P);Trt=lift(1,dP);Ttt=lift(2,P)
    Rho=sp.hstack([sp.identity(nr),sp.csr_matrix((nr,nE+nC))]).tocsr()
    act=Rho+(Trr+2*Ttt if mode!='none' else 0*Rho)
    # interior moments: int act P_l r^{1-l} ; angular: rho are point masses (volume measure), stress needs quadrature weights
    x,wq=leggauss(nc);W=np.r_[0,wq,0]
    # treat rho as density with weights: endpoints weight tiny -> drop endpoints mass (w=0)
    vol=lambda p:np.kron(rm**p*dr,W*2*np.pi)
    Aeq=[];beq=[]
    for l in range(2,L+1):Aeq.append((sp.csr_matrix(vol(1-l)*np.tile(P[:,l],N))@act).toarray().ravel());beq.append(0)
    M=np.r_[vol(2),np.zeros(nE+nC)];Aeq.append(M);beq.append(1)
    for e in ends:Aeq.append(e);beq.append(0)
    g=(sp.csr_matrix(vol(0)*np.tile(c,N))@act).toarray().ravel()
    ub=[]
    if mode!='none':
        for a in(1,-1):
            for b in(1,-1):
                ub+= [a*Trr+b*Trt-Rho,a*Ttt+b*Trt-Rho]
    if mode=='sec': ub.append(-(Rho+Trr+2*Ttt))
    bounds=[(0,None)]*nr+[(None,None)]*(nE+nC)
    if mode=='none':bounds=[(0,None)]*nr+[(0,0)]*(nE+nC)
    kw=dict(A_ub=sp.vstack(ub).tocsr(),b_ub=np.zeros(sum(q.shape[0] for q in ub))) if ub else {}
    res=linprog(-g,A_eq=np.array(Aeq),b_eq=beq,bounds=bounds,method='highs-ipm',options=dict(time_limit=50),**kw)
    return -res.fun if res.fun is not None else None,res.message[:40]
if __name__ == "__main__":
    edges = 1+np.array([0, .01, .02, .04, .07, .11, .16, .22, .3, .4, .52, .66, .82, 1.0, 1.25, 1.5])
    v = {k: run(k, edges)[0] for k in ('none', 'sec', 'dec')}
    print('best a R0^2/m, tides removed up to l=24:', {k: round(x, 5) for k, x in v.items()})
    bad = abs(v['none']-v['sec']) > 1e-6 or not 1/3 < v['sec'] < 0.336 or v['dec'] < 0.40
    print('SEC gives the same limit as no stress; DEC alone permits more:', 'FAIL' if bad else 'PASS'); sys.exit(int(bad))
