"""Extract, resume, and merge the atlas. Launch from the project-local Python environment."""
from atlas_io import *
import argparse
import csv
import hashlib
from concurrent.futures import ProcessPoolExecutor, as_completed

STAGES=("geometry","fixed","subset","sensitivity","lock")
CACHE=DATA/"rows"

def one(stage, item, force):
    fid,R,c=item
    path=CACHE/stage/(fid+".json")
    digest=hashlib.sha256(R.tobytes()+c.tobytes()).hexdigest()
    if not force and path.exists():
        saved = json.loads(path.read_text())
        if saved.get("input_sha256")==digest and (stage!="lock" or saved.get("lock_schema_version")==2):
            return fid
    if stage=="geometry":
        from geometry import measure
        out=measure(R,c)
    elif stage=="fixed":
        from fixed_effects import full,gurvits
        out=full(R,c)
        out.update(gurvits(R,c))
    elif stage=="subset":
        from subset_metrics import measure
        out=measure(R,c)
    elif stage=="sensitivity":
        from fixed_effects import directional
        out=directional(R,c)
    else:
        from visibility import analyze_visibility
        fixed = CACHE/"fixed"/(fid+".json")
        hint = json.loads(fixed.read_text()).get("v_true") if fixed.exists() else None
        out,cert=analyze_visibility(R,c,v_true=hint)
        dump(DATA/"certificates"/(fid+".json"),cert)
    dump(path,dict(frame_id=fid,input_sha256=digest,**out))
    return fid

def meta():
    by_id={}
    for file in ("corpus_meta","geodesics_meta"):
        for line in (DATA/(file+".jsonl")).read_text().splitlines():
            x=json.loads(line)
            if file=="geodesics_meta": x["regime"]="geodesic"
            by_id[x["frame_id"]]=x
    return by_id

def merge():
    metadata=meta()
    rows=[]
    reports=DATA/"n8_global_min_report.json"
    census=json.loads(reports.read_text()) if reports.exists() else None
    for fid,R,c in frames():
        m=metadata[fid]
        row=dict(frame_id=fid,regime=m["regime"],n=len(c),path=m.get("path"),t=m.get("t") if m.get("path") else None,
                 landmark=m.get("landmark"),n8_global_min_report="data/n8_global_min_report.json" if len(c)==8 and reports.exists() else None,
                 geodesic_transitions="data/empirical_report.json#geodesic_transitions" if m.get("path") else None)
        for stage in STAGES:
            p=CACHE/stage/(fid+".json")
            if p.exists():
                result=json.loads(p.read_text())
                if result.pop("input_sha256",None)!=hashlib.sha256(R.tobytes()+c.tobytes()).hexdigest():
                    raise ValueError(f"Stale {stage} result for {fid}. Re-run the extraction stage.")
                row.update(result)
        if row.get("binary_max_surplus") is not None:
            hi=row.get("v_leakage_unrestricted_hi")
            row["dual_evaluation_visibility"]=row.get("v_leakage_unrestricted_lo") if hi==1.0 else hi
        if row.get("dual_gram_cond") is not None:
            row["dual_gram_cond_nonzero"]=row["dual_gram_cond"]
            if row.get("dual_gram_is_singular"): row["dual_gram_cond"]=None
        if len(c)==8 and census:
            row["n8_census_best_v_true"]=census["best"]["minimum"]
            row["n8_census_sdp_evaluations"]=census["solver_evaluations"]
        rows.append(row)
    from analyze_atlas import transitions
    events=transitions([{k:json.dumps(v) if isinstance(v,(dict,list)) else v for k,v in r.items()} for r in rows])
    for row in rows:
        if row.get("path"):
            row["geodesic_switches_ending_here"]=[x["field"] for x in events[row["path"]]["switches"] if x["right_frame_id"]==row["frame_id"]]
    keys=list(dict.fromkeys(k for row in rows for k in row))
    both=[{k:r.get(k) for k in keys} for r in rows]
    for kind in ("csv","jsonl"):
        target=DATA/("atlas_50."+kind)
        tmp=target.with_suffix(".tmp")
        with tmp.open("w") as stream:
            if kind=="csv":
                writer=csv.DictWriter(stream,fieldnames=keys)
                writer.writeheader()
                writer.writerows(both)
            else:
                for row in both: stream.write(json.dumps(row,allow_nan=False)+"\n")
        tmp.replace(target)
    from coverage import write
    write(both)
    print(f"Merged {len(rows)} frames and {len(keys)} fields.",flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--stage",choices=(*STAGES,"merge","all"),default="all")
    p.add_argument("--jobs",type=int,default=6)
    p.add_argument("--force",action="store_true")
    p.add_argument("--id",action="append",help="process selected frame IDs")
    args=p.parse_args()
    if args.stage=="merge":
        merge(); return
    items=[i for i in frames() if not args.id or i[0] in args.id]
    # Sample each generator and path early on long runs.
    import random
    random.Random(134).shuffle(items)
    for stage in STAGES if args.stage=="all" else (args.stage,):
        (CACHE/stage).mkdir(parents=True,exist_ok=True)
        (DATA/"certificates").mkdir(exist_ok=True)
        with ProcessPoolExecutor(max_workers=args.jobs) as pool:
            pending={pool.submit(one,stage,i,args.force):i[0] for i in items}
            failures=[]
            for k,f in enumerate(as_completed(pending),1):
                try: f.result()
                except Exception as exc:
                    print(f'{stage} {pending[f]} ERROR {exc!r}',flush=True)
                    failures.append(pending[f])
                if k%50==0: print(f'{stage}: {k}/{len(pending)}',flush=True)
        if failures: raise RuntimeError(f"{stage} failed for {failures}")
    if args.stage=="all": merge()

if __name__=="__main__": main()
