"""Exhaustive subset comparisons, using isotropic dual bounds for pruning."""
from atlas_io import *
from itertools import combinations
from visibility import onb_libraries, subset_search, fidelity_bounds, full_solver

def measure(R,c):
    n=len(c)
    *_,ids,pol=onb_libraries(R)
    # At most 2*(#subsets)*ceil(log2(1/tol)) calls, including feasibility probes.
    tol=2e-5
    results=subset_search(R,ids,pol,1.,tol,20000)
    out={}
    for k,(lo,hi,winner,count) in results.items():
        out.update({f"v_best_{k}subset":lo, f"v_best_{k}subset_upper":hi,
                    f"v_best_{k}subset_labels":list(winner),f"v_best_{k}subset_sdp_calls":count})
    lower,upper=fidelity_bounds(R,ids,pol)
    lut={tuple(T):(l,u) for T,l,u in zip(ids,lower,upper)}
    unclear=False
    for k in range(3,n+1):
        if k in results:
            lo,hi,labels,_=results[k]
            if lo>=0.75:
                out.update(k_min_at_075=k if not unclear else None,k_min_at_075_upper=k,k_min_labels=list(labels))
                break
            if hi<0.75: continue
        candidates=[]
        for labels in combinations(range(n),k):
            sub=[lut[t] for t in combinations(labels,3)]
            if max(t[1] for t in sub)<.75: continue
            candidates.append((max(t[0] for t in sub),labels))
        witness=None
        this_unclear=False
        for _,labels in sorted(candidates,reverse=True):
            _,solve=full_solver(R[list(labels)])
            r=solve(.75)
            if r is None or abs(r[0])<1e-8:
                this_unclear=True
                continue
            if r[0]>0:
                witness=labels;break
        if witness:
            out.update(k_min_at_075=k if not unclear else None,k_min_at_075_upper=k,k_min_labels=list(witness))
            break
        unclear=unclear or this_unclear
    return out
