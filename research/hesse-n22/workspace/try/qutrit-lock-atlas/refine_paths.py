"""Resolve observed three-to-four label changes along the stored Grassmann paths."""
from atlas_io import *
from visibility import fidelity_bounds, full_solver
from itertools import combinations
from functools import lru_cache

def admits_three(rays):
    idx=np.array(list(combinations(range(len(rays)),3)))
    u,_,h=np.linalg.svd(rays[idx].transpose(0,2,1))
    lo,hi=fidelity_bounds(rays,idx,u@h)
    if lo.max()>.75+1e-8: return True
    uncertain=False
    for k in np.argsort(lo)[::-1]:
        if hi[k]<.75-1e-8: continue
        _,solve=full_solver(rays[idx[k]])
        z=solve(.75)
        if z is None or abs(z[0])<=3e-9:
            uncertain=True
            continue
        if z[0]>0: return True
    return None if uncertain else False

def between(A,B,t):
    U,s,Vh=np.linalg.svd(A.conj().T@B)
    P=A@U
    residual=B@Vh.conj().T-P*s
    sn=np.linalg.norm(residual,axis=0)
    angle=np.arctan2(sn,s)
    normal=np.divide(residual,sn,out=np.zeros_like(residual),where=sn>1e-14)
    Y=(P*np.cos(t*angle)+normal*np.sin(t*angle))@U.conj().T
    return Y/np.linalg.norm(Y,axis=1)[:,None]

def run():
    data=np.load(DATA/"geodesics.npz")
    result={}
    for name in np.unique(data["path"]):
        take=np.where(data["path"]==name)[0]
        pairs=[]
        for i,j in zip(take,take[1:]):
            left,right=map(str,data["frame_id"][[i,j]])
            root=DATA/"rows/subset"
            k1,k2=[json.loads((root/(fid+".json")).read_text())["k_min_at_075"] for fid in (left,right)]
            if (k1==3)==(k2==3): continue
            n=int(data["n"][i])
            A,B=data["rays"][[i,j],:n]*np.sqrt(data["weights"][[i,j],:n,None])
            low,high=0.,1.
            for _ in range(19):
                mid=(low+high)/2; side=admits_three(between(A,B,mid))
                if side is None:
                    # Keep the previous signed bracket when the tests reach the solver noise floor.
                    break
                if side==(k1==3): low=mid
                else: high=mid
            t0,t1=data["t"][[i,j]]
            pairs.append(dict(left_frame=left,right_frame=right,k_left=k1,k_right=k2,t_left=t0+(t1-t0)*low,t_right=t0+(t1-t0)*high))
        result[str(name)]=pairs
    dump(DATA/"geodesic_support_refinements.json",{"scope":"Observed changes in existence of a three-label 3/4 leakage simulator. Numerical signed brackets; multiple or tangential roots within one grid cell remain possible.","paths":result})

if __name__=="__main__": run()
