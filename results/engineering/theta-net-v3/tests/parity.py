# (c) 2026 Vlad-Andrei Pomirleanu
"""Three full differentiations of identical frozen inputs in each direction and state."""
from pathlib import Path
import hashlib,json,itertools
import numpy as np
from omega.runtime import setup
from omega import guards
from inputs import SETS,AUTHOR,read,save,dataset
from storage import signature,save_weights,load_weights
from theta3.model import initialize,prepare
from theta3.training import Solver
from theta3.loss import calibration
from tests.finite import capture
from tests.difference import compare

STATE=Path("results/phase")
FITTED=STATE/"fitted.npz"
ENGINES=("metal","mlx","cpu")
MODES=("initial","fitted")
def fit():
    if FITTED.exists():
        r=read(STATE/"fit.json")
        if signature(load_weights(FITTED))!=r["fitted"] or len(r["steps"])!=160:
            raise ValueError("Frozen fit digest")
        return dict(author=AUTHOR,reused=True,digest=r["fitted"],steps=len(r["steps"]))
    STATE.mkdir(exist_ok=True,parents=True)
    o=setup("metal")
    training={t:dataset(t)["train"] for t in SETS}
    prior=read("protocol/prior.json")["by_task"]
    for t,items in training.items():
        if calibration(items)!=prior[t]:raise ValueError("Training prior "+t)
    solver=Solver(o,prior["A"]["logit"],0)
    rng=np.random.default_rng(413)
    steps=[]
    for step in range(160):
        task=SETS[step%5]
        i=int(rng.integers(len(training[task])))
        e=training[task][i]
        solver.prior=prior[task]["logit"]
        loss=solver.update(o.convert(prepare(e,task)),o.array(e["X"]),.0002,rate=.01)
        steps.append([task,i,float(loss.item())])
        if (step+1)%40==0:print("Fitted updates",step+1,flush=True)
    p=solver.readout()
    o.finite(p)
    w={k:o.numpy(v).copy() for k,v in p.items()}
    save_weights(FITTED,w)
    body=dict(author=AUTHOR,steps=steps,initial=signature(initialize(0)),fitted=signature(w),
              trainable=solver.params,teleports=solver.step//100)
    save(STATE/"fit.json",body)
    return dict(author=AUTHOR,reused=False,digest=body["fitted"],steps=len(steps))

def cases():
    prior=read("protocol/prior.json")["by_task"]
    for t in SETS:
        validation=dataset(t)["val"]
        if t=="A":
            examples=[e for n in (64,128,256) for e in [r for r in validation if len(r["X"])==n][:2]]
        else:
            exams=sorted(range(len(validation)),key=lambda i:(len(validation[i]["X"]),i))
            examples=[validation[0],validation[next(i for i in reversed(exams) if i!=0)]]
        for j,e in enumerate(examples):
            yield f"{t}-{j}",t,e,prior[t]["logit"]

def compare_all(folder,mode):
    w=initialize(0) if mode=="initial" else load_weights(FITTED)
    values=[];repetitions=[];labelset=set()
    for name,t,e,bias in cases():
        b=prepare(e,t)
        out={}
        for engine in ENGINES:
            o=setup(engine)
            r=capture(o,b,w,e["X"],bias)
            a=signature(r)
            r2=capture(o,b,w,e["X"],bias)
            if signature(r2)!=a:
                repetitions.append([name,engine,[k for k in r if r[k].tobytes()!=r2[k].tobytes()]])
            out[engine]=r
        for first,last in itertools.permutations(ENGINES,2):
            label=f"{mode}/{name}/{first}/{last}"
            if label in labelset:raise ValueError("Duplicate direction")
            labelset.add(label)
            result=compare(out[first],out[last])
            values.append(dict(author=AUTHOR,label=label,n=len(e["X"]),**result))
        rows=values[-6:]
        print(mode,name,len(e["X"]),round(max(x["max_output"] for x in rows)*1.e6,3),
              round(max(x["max_gradient"] for x in rows)*1.e6,3),
              sorted(set(k for x in rows for k in x["failed_gradients"]))[:8],
              sorted(set(k for x in rows for k in x["failed_outputs"]))[:8],flush=True)
    report=dict(author=AUTHOR,mode=mode,checks=len(values),repeat_mismatch=repetitions,
               worst_output=max(a["max_output"] for a in values),worst_gradient=max(a["max_gradient"] for a in values),
               passed=not repetitions and len(values)>=84 and all(q["pass_strict"] for q in values),
               cases=values,weights=signature(w))
    return report
