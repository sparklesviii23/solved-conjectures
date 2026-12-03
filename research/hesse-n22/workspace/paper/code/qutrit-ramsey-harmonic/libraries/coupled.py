"""Coupled first-order limit model at a two-pair collision (Pair-tangents.md):
one splitting direction per pair fixes all its clocks through M_q(d)."""
import numpy as np,sys,warnings
warnings.filterwarnings("ignore")
from coarse import *
from wtau import retract,w
def split_basis(p,q,d):
    Pm=pr(p);Q=pr(q); ev,V=np.linalg.eigh(Q-Pm)
    um,k,up=V[:,0],V[:,1],V[:,2]
    D=np.outer(p,d.conj())+np.outer(d,p.conj())
    a=np.vdot(um,D@um).real; b=np.vdot(um,D@k)
    M=np.array([[1.5*a,2*b],[2*np.conj(b),-1.5*a]])
    m=np.sqrt(1.5*1.5*a*a+4*abs(b)**2)
    _,E=np.linalg.eigh(M)
    return np.stack([up,E[0,0]*um+E[1,0]*k,E[0,1]*um+E[1,1]*k],axis=1),m
def model(x,mode="coupled"):
    """x: 7 rays (42) + 2 directions (12). Returns P (9 projectors), library, R9, dirs, min m."""
    r7=(x[:21]+1j*x[21:42]).reshape(7,3)
    R=retract(np.vstack([r7[0],r7[0],r7[1],r7[1],r7[2:]]))
    if R is None: return None
    G=abs(R.conj()@R.T)
    dist=[R[0],R[2]]+list(R[4:]); idx=[0,2,4,5,6,7,8]
    for i,j in combinations(range(7),2):
        if abs(np.vdot(dist[i],dist[j]))>1-1e-5: return None
    P=projs(R); lib=[]
    for t in combinations(idx,3):
        Q,s,g=clock_basis(P,*t)
        if s<1e-7: return None
        lib.append(fine(Q))
    dd=(x[42:48]+1j*x[48:54]).reshape(2,3); mm=9; ds=[]
    for a,pi in enumerate((0,1)):
        p=dist[pi]; d=dd[a]-p*np.vdot(p,dd[a]); n=np.linalg.norm(d)
        if n<1e-6: return None
        d/=n; ds.append(d)
        for qi in range(7):
            if qi==pi: continue
            if mode=="fixed": continue
            B,m=split_basis(p,dist[qi],d); mm=min(mm,m)
            lib.append(coarse(B[:,0]) if mode=="coarse" else fine(B))
    return P,lib,R,ds,mm
def real_frame(R,ds,t):
    R=R.copy(); R[0]=R[0]+t*ds[0]; R[1]=R[1]-t*ds[0]; R[2]=R[2]+t*ds[1]; R[3]=R[3]-t*ds[1]
    return retract(R)
if __name__=="__main__":
    rng=np.random.default_rng(1)
    for trial in range(3):
        while True:
            x=rng.normal(size=54); r=model(x)
            if r is not None: break
        P,lib,R,ds,mm=r
        vl=vis_pvm(lib,P)
        print("limit",round(vl,6),"min m",round(mm,3),"real t=1e-3,1e-4,1e-5:",[round(w(real_frame(R,ds,t),0)[0],6) for t in (1e-3,1e-4,1e-5)],
              "fixed",round(vis_pvm(model(x,"fixed")[1],P),6),"coarse",round(vis_pvm(model(x,"coarse")[1],P),6))
