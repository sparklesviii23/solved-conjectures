# (c) 2026 Vlad-Andrei Pomirleanu
import json
from pathlib import Path
import math
from gate import dense
from verify_omega2 import verify_matrix, read, require
from omega2.model import initialize

ROOT=Path("results")
CASES={s+str(n) for n in (64,128,256) for s in ("val","challenge")}

def section(device,key):
    if device in ("metal","cpu","mlx"):
        return read(ROOT/(key+"_"+device+".json"))
    result=read(ROOT/device/(key+".json"))
    require(result["status"]=="complete")
    return result["payload"]

def evaluate(device):
    remote=device not in ("cpu","metal","mlx")
    out={}
    for key,count in (("legacy",85),("components",9)):
        if remote:
            row=read(ROOT/device/(key+".json"))
            require(row["status"]=="complete")
            msg=row["output"]
        else:msg=(ROOT/(("" if key=="legacy" else "operators_")+device+".log")).read_text()
        require(f"{count} passed in" in msg)
        out[key]=count
    gate=section(device,"gate")
    out["pivots"]=gate["pivots"]==section("metal","gate")["pivots"]
    for k,z in zip(("literal","corrected"),dense()):
        err,mass=verify_matrix(gate[k],z)
        out[k]=dict(entry=err,mass=mass,pass_cap=mass<=.500001)
    pad=section(device,"padding" if remote else "pad")
    require(set(pad)=={"20","45","57","81"})
    out["scramble"]=all(r["scramble"] is True for r in pad.values())
    out["padding"]=max(a for r in pad.values() for a in r["absolute"].values())
    for name in ('initial','fitted'):
        cases=section(device,name)
        require(set(cases)==CASES)
        results=[]
        for key,d in cases.items():
            require(set(d["gradients"])==set(initialize()))
            require(set(d["outputs"])=={'X','seed','P','capacity','d0','d1','E','chi','index','mask','scores','distances','loss'})
            require(len(d["repeat"])==2 and all(type(v)==bool for v in d["repeat"]))
            for group in ('outputs','gradients'):
                require(all(x is not None and math.isfinite(x) and x>=0 for x in d[group].values()))
            top=max(d["gradients"].values())
            value=max(d["outputs"].values())
            require(top==d["max_gradient"] and (max(top,value)<1e-5)==d["pass_strict"])
            results.append(dict(case=key,outputs=value,gradients=top,repeats=all(d['repeat']),passed=max(top,value)<1e-5 and all(d['repeat'])))
        out[name]=results
    out['passed']=out['pivots'] and out['corrected']['pass_cap'] and out['scramble'] and out['padding']<1e-6 and all(d['passed'] for m in ('initial','fitted') for d in out[m])
    return out

if __name__=='__main__':
    import sys
    for device in sys.argv[1:]:
        data=evaluate(device)
        print(device,data['passed'],data['padding'],[(key, sum(r["passed"] for r in data[key]),max(r["gradients"] for r in data[key])) for key in ('initial','fitted')])

