# (c) 2026 Vlad-Andrei Pomirleanu
"""Retain the last finite state and compare the two differentiated objectives."""
from calibrate_graph import *
from theta.loss import loss
from theta.training import flat
from local_trial import rate


def inspect(solver,vector,b,target):
    o=solver.o
    w=solver.unravel(vector)
    outputs=forward(o,w,b,solver.prior,True,solver.cfg)
    def score(p):
        return loss(o,b,forward(o,p,b,solver.prior,True,solver.cfg),target)
    def describe(q):
        a=o.numpy(q)
        live=np.isfinite(a)
        return [int((~live).sum()),float(np.max(abs(a[live]),initial=0.))]
    def run(fn):
        val,gr=fn()
        return dict(value=describe(val),gradients={k:describe(v) for k,v in gr.items()})
    solver.w=vector
    return dict(compiled=run(lambda:solver.compiled_step(b,target)),
                plain=run(lambda:o.xp.value_and_grad(score)(w)),
                fields={k:describe(v) for k,v in outputs.items()})


def run(name,task,seed,seconds=300,peak=.001,tail=0.):
    o=setup("metal")
    cfg=Config()
    examples=dataset(task)["train"]
    bias=calibration(examples)["logit"]
    solver=Solver(o,bias,seed,cfg)
    blocks=[prepare(ex,task,cfg) for ex in examples]
    rng=np.random.default_rng(seed)
    trace=[]
    clock=time.perf_counter_ns
    duration=round(seconds*1.e9)
    total=0
    schedule=dict(warmup_steps=100,peak_rate=peak,final_fraction=.05)
    failure=None
    for step in range(1,100000):
        i=int(rng.integers(len(examples)))
        lr=rate(step,total,duration,schedule,task)
        if tail:lr*=.015+.985/(1.+(total*1.e-9/tail)**3)
        vec=solver.w
        b=o.convert(blocks[i])
        y=o.array(examples[i]["X"])
        t=clock()
        try:
            val=solver.update(b,y,lr)
            o.sync(val)
        except FloatingPointError:
            failure=dict(step=step,index=i,ns=total,rate=lr)
            break
        total+=clock()-t
        if step%1000==0 or total>=duration:
            q=dict(step=step,ns=total,rate=lr,loss=float(val.item()),
                   weight=float(o.xp.abs(solver.w).max().item()))
            print(q,flush=True)
            trace.append(q)
        if total>=duration:break
    path=Path(".cache")/(name+".npz")
    save_weights(path,{k:o.numpy(v) for k,v in solver.unravel(vec).items()})
    if failure:
        print("Observed",failure,flush=True)
        failure.update(inspect(solver,vec,b,y))
        for mode in ("plain","compiled"):
            v=failure[mode]
            print(mode,v["value"],[(k,q) for k,q in v["gradients"].items() if q[0] or q[1]>1.e7],flush=True)
        print(failure["fields"],flush=True)
    record(name,dict(task=task,configuration=asdict(cfg),seed=seed,observations=trace,
                     training_failure=failure,steps=step,ns=total,state=digest(path),
                     schedule=schedule,tail=tail,budget=duration))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2],int(sys.argv[3]),*map(float,sys.argv[4:]))

