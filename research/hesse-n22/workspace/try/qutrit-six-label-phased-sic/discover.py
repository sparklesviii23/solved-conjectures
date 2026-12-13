from six import *
import subsets
from itertools import permutations,combinations
import json
from pathlib import Path
src=Path(__file__).resolve().parent
scale=10**14
S=sub(1)
vH=(1+4*np.cos(np.pi/9))/6
old=subsets.settings
def newsettings():
    s=old();s.max_iter=300;s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=2.e-10
    s.tol_infeas_abs=s.tol_infeas_rel=1.e-10
    return s
subsets.settings=newsettings
def unit(t):return np.exp(2j*np.arctan(np.sqrt(3)*t))
def herm(z):
    M=np.zeros((6,6))
    i,j=np.tril_indices(6)
    M[i,j]=M[j,i]=z*np.where(i==j,1.,np.sqrt(.5))
    return M[:3,:3]+M[3:,3:]+1j*(M[3:,:3]-M[:3,3:])
def blocks(t):
    angle=2*np.arctan(np.sqrt(3)*t)
    V=rays(angle)[list(S)]
    v0=vH+.13*t-.25*t*t
    val,stat,c,z,res=many(V,v=v0)
    Z=np.array([herm(y)for y in z[25:].reshape(-1,21)])
    assert len(Z)==90
    D=Z[30:].reshape(20,3,3,3);B=Z[:30]
    a=tr(D)/3
    w=a.mean(axis=1)
    T0=D-col(a)*I
    E=T0-T0.mean(axis=1,keepdims=True)+col(w)[:,None]*I
    return val,stat,res,V,B,E
def positive(M):
    return M+max(0.,2.e-13-np.linalg.eigvalsh(M).min())*I
def evaluate(t,verbose=True):
    val,stat,res,V,B,D=blocks(t)
    Z=np.zeros((6,3,3),complex)
    for (i,j),A in zip(permutations(range(6),2),B):
        if tr(A)<1.e-12:continue
        L=positive(A)
        Z[i]+=L;Z[j]+=tr(L)*I-L
    for J,X in zip(combinations(range(6),3),D):
        if tr(X).sum()<1.e-12:continue
        X=X+max(0.,2.e-13-np.linalg.eigvalsh(X).min())*I
        Z[list(J)]+=X
    Y=planes(V)
    f=vH+.13*t-.25*t*t
    G=(1-f)/3*col(tr(Z))*I-Z
    l=np.linalg.eigvalsh(adj(Y)@G@Y)
    if verbose:print(t,val,stat,res,l.min(),l.max(),tr(B).sum(),tr(D).sum(),flush=True)
    return B,D
if __name__=="__main__":
    for t in (0.,.00001,.00005,.0001,.0002,.0005,.001,.005,.01,.025,.05,.08,.102):evaluate(t)
