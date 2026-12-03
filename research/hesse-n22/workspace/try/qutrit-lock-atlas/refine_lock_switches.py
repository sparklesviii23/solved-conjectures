"""Numerically localize observed changes in the specified lock diagnostics on each path."""
from atlas_io import *
from concurrent.futures import ProcessPoolExecutor
import argparse
from refine_paths import between
from analyze_atlas import transitions
from visibility import Restricted, full_solver, effects_from_full, fast_bracket, onb_libraries, perp_basis

def state(rays,field):
    if field=="zero_bias_gap_gt_1e-5":
        V=np.asarray([perp_basis(r) for r in rays])
        polar,_,_,pair,_,_=onb_libraries(rays)
        library=np.concatenate((polar,pair))
        R=Restricted(library,V)
        a,b,*_=fast_bracket(R.solve,0.,1.)
        if a is None or b is None: return None
        Z=Restricted(library,V,zero_bias=True)
        c,d,*_=fast_bracket(Z.solve,0.,b)
        if c is None or d is None: return None
        return True if a-d>1e-5 else False if b-c<=1e-5 else None
    model,solve=full_solver(rays)
    lo,hi,witness,_=fast_bracket(solve,0.,1.,derivative_index=3)
    if witness is None or hi-lo>2e-5: return None
    x=witness[1]
    if field=="active_support_k_opt":
        effect=effects_from_full(model,x)
        return int(sum(effect.trace(axis1=1,axis2=2).real>1e-4))
    from math import comb
    n=len(rays); a=17*comb(n,3); b=a+9*n*(n-1)
    masses=np.array([sum(x[:a:17]),sum(x[a:b:9]),sum(x[b:-1])])
    if field=="basis_pattern_2_plus_1_gt_1e-4": return bool(masses[1]/masses.sum()>1e-4)
    return str(3-int(masses.argmax())) if np.ptp(np.sort(masses)[-2:])>1e-5 else None

def localize(job):
    entry,A,B=job; field=entry["field"]
    ans=dict(entry)
    low,high=0.,1.
    s1,s2=entry["left_value"],entry["right_value"]
    # A near-optimal decomposition is allowed to vary with the solver's search
    # history. Require that this independent selection reproduces both endpoints.
    if state(between(A,B,0),field)!=s1 or state(between(A,B,1),field)!=s2:
        ans["status"]="endpoint_selection_not_reproduced";return ans
    status="localized_numerically"
    for _ in range(10):
        mid=(low+high)/2
        here=state(between(A,B,mid),field)
        if here==s1: low=mid
        elif here==s2: high=mid
        else:
            status="intermediate_or_unresolved_state";break
    t0,t1=entry["left"],entry["right"]
    ans.update(t_left_refined=t0+(t1-t0)*low,t_right_refined=t0+(t1-t0)*high,status=status)
    return ans

def run(jobs,minority_only=False):
    with np.load(DATA/"geodesics.npz") as src:
        raw={str(fid):R[:n]*np.sqrt(c[:n,None]) for fid,R,c,n in zip(src["frame_id"],src["rays"],src["weights"],src["n"])}
        rows=[]
        for i,fid in enumerate(src["frame_id"]):
            row=json.loads((DATA/"rows/lock"/(str(fid)+".json")).read_text())
            row.update(path=str(src["path"][i]),t=float(src["t"][i]))
            rows.append(row)
    events=transitions(rows)
    tasks=[(dict(sw,path=name),raw[sw["left_frame_id"]],raw[sw["right_frame_id"]])
           for name,data in events.items() for sw in data["switches"] if sw["field"]!="k_min_at_075"]
    key=lambda r:(r["left_frame_id"],r["right_frame_id"],r["field"])
    out=DATA/"geodesic_lock_refinements.json"
    supplement=DATA/"geodesic_pattern_refinements.json"
    sources=[supplement] if minority_only else [out,supplement]
    previous={key(r):r for file in sources if file.exists() for r in json.loads(file.read_text())["events"]}
    if minority_only:
        tasks=[t for t in tasks if t[0]["field"]=="basis_pattern_2_plus_1_gt_1e-4"]
        out=supplement
    need=[t for t in tasks if key(t[0]) not in previous]
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for row in pool.map(localize,need): previous[key(row)]=row
    results=[previous[key(t[0])] for t in tasks]
    dump(out,{"scope":"Grid-detected changes in chosen numerical diagnostics. Endpoints retested independently. Exact intrinsic transitions need a unique optimizer and analytic continuation; hidden recrossings remain possible.","events":results})
    print("Evaluated",len(results),"observed lock transitions.",flush=True)

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--jobs",type=int,default=3)
    p.add_argument("--minority-only",action="store_true")
    args=p.parse_args()
    run(args.jobs,args.minority_only)
