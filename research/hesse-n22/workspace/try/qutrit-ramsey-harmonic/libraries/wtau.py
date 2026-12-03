"""w_tau(F): visibility LP with each clock measurement coarsened over eigenphase clusters
closer than chord gap tau. w_tau <= true 84-clock visibility for every tau."""
import numpy as np,sys,json,warnings
warnings.filterwarnings("ignore")
from coarse import *
TR=list(combinations(range(9),3))
def retract(R,it=3000):
    R=R/np.linalg.norm(R,axis=1,keepdims=True)
    for _ in range(it):
        S=R.T@R.conj()   # sum of |r><r| transposed convention: rows are rays
        w,V=np.linalg.eigh(S/3)
        if w[0]<1e-9: return None
        R=R@((V*w**-.5)@V.conj().T).T
        nr=np.linalg.norm(R,axis=1,keepdims=True); R=R/nr
        if abs(nr-1).max()<1e-12: return R
    return R if abs(nr-1).max()<1e-8 else None
def pvms(R,tau):
    P=projs(R); out=[]; ncoarse=0
    for t in TR:
        C=P[t[0]]+W**2*P[t[1]]+W*P[t[2]]
        u,s,vh=np.linalg.svd(C)
        if s[1]<1e-7: ncoarse+=1; continue
        ev,V=np.linalg.eig(u@vh); Q,_=np.linalg.qr(V)
        # recompute phases for the orthonormalised vectors
        U=u@vh; ev=np.array([np.vdot(Q[:,c],U@Q[:,c]) for c in range(3)])
        g=lambda a,b: abs(ev[a]-ev[b])<tau
        g01,g02,g12=g(0,1),g(0,2),g(1,2)
        k=g01+g02+g12
        if k==0: out.append(fine(Q)); continue
        ncoarse+=1
        if k>=2: continue
        lone=2 if g01 else (1 if g02 else 0)
        # isolated eigenvector from the spectral projector, robust to eig mixing
        out.append(coarse(Q[:,lone]))
    return P,out,ncoarse
def w(R,tau):
    P,lib,nc=pvms(R,tau); return vis_pvm(lib,P),nc
if __name__=="__main__":
    S="../search/"
    for name in ["lowest-numerical.json","reducible-best.json","stable-partition-sub-Hesse.json","sub-Hesse-refined.json","full-rank-near-Hesse.json"]:
        try: d=json.load(open(S+name))
        except Exception as e: print(name,"missing",e); continue
        r=np.array(d["rays"]); R=r[...,0]+1j*r[...,1]
        if R.shape!=(9,3): R=R.reshape(9,3)
        print(name,"clock",d.get("clock"),[ (tau,)+tuple(np.round(w(R,tau),6)) for tau in (0,1e-3,1e-2,5e-2,.2)])
