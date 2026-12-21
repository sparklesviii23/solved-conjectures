# (c) 2026 Vlad-Andrei Pomirleanu
"""A synchronized fitting budget and the earliest maximizing validation checkpoint."""
import time
import numpy as np
from omega.runtime import info, memory, reset_peak
from inputs import dataset, signature, read, AUTHOR, ROOT
from evaluation import score_one, group_by_input, contact_table, class_summary
from theta3.config import Config
from theta3.model import prepare
from theta3.training import Solver
from custody import digest
from omega import guards

PUBLIC=("R1","Scratch","R2")
CRITERIA=ROOT/"protocol/criteria.json"
CALIBRATION=ROOT/"protocol/prior.json"

def environment(o):
    return dict(info(o),author=AUTHOR,precision="FP32 / H64 FP16 with FP32 sum / INT8 / Z32")

def cadence(task,elapsed,budget):
    c=read(CRITERIA)["cadence"]
    at=c.get(task,c["public"])
    if at[-1]*10**9!=budget:raise ValueError("Invalid budget")
    return next((t*10**9 for t in at if t*10**9>elapsed),budget)

class Unified:
    def __init__(self, o, task, seed):
        self.o = o
        self.task = task
        self.tr = Solver(o, read(CALIBRATION)["by_task"][task]["logit"], seed)
        self.params = self.tr.params

    def prepare(self, e):
        return prepare(e,self.task,Config())

    def update(self,b,y,rate):
        return self.tr.update(self.o.convert(b),self.o.array(y),rate)

    def snapshot(self):
        return self.tr.readout()

    def predict(self, b, w):
        o = self.o
        from theta3.model import forward

        result = forward(o, w, o.convert(b), self.tr.prior)
        o.finite(result)
        aux = {}
        if "E" in result:
            energy = o.numpy(result["E"])
            aux.update(energy=energy.tolist(), sheet=int(np.argmin(energy)))
        if "order" in result:
            from funnel import encode

            aux.update(encode(b, o.numpy(result["order"]), aux["sheet"]))
            aux["hand_score"] = float(result["polarity"].item())
        return o.numpy(result["X"]).copy(), aux


def rate(step,t,budget,s,task=None):
    warm = min(1.0, step / s["warmup_steps"])
    minimum = s["final_fraction"]
    decay = minimum + 0.5 * (1.0 - minimum) * (1.0 + np.cos(np.pi * t / budget))
    if task in ("A","D") and s.get("relax_"+task,0.)>0.:
        tau = max(s["relax_"+task]*budget,1.)
        tail = s["tail_"+task]
        decay *= tail + (1.-tail)/(1.+(t/tau)**3)
    peak=s.get("peak_"+str(task),s["peak_rate"])
    return float(peak * warm * decay)


def evaluate(tr, task, examples, cache, state, save=False):
    items = []
    for e, b in zip(examples, cache, strict=True):
        t = time.perf_counter_ns()
        x, aux = tr.predict(b, state)
        dt = time.perf_counter_ns() - t
        scores = score_one(task, x, e)
        if save:
            row = dict(
                author=AUTHOR,source=signature(e, task),
                n=len(x),
                scores=scores,
                ns=dt,
                coordinates=x.tolist(),
                aux=aux,
            )
        else:
            row = scores
        items.append(row)
    if not save:
        return items
    result = dict(author=AUTHOR,rows=items, mean=class_summary(items))
    if task in PUBLIC:
        result["contacts"] = contact_table([r["scores"] for r in items])
    if task in ("R1", "Scratch"):
        groups = group_by_input(task, items, examples)
        result.update(groups=groups, grouped=contact_table(groups))
        from funnel import inventory

        result["funnel"] = inventory(items, examples)
    return result


def score_selection(r,key):
    if key=="shape":
        return r["agreement"]-.034*r["rmsd"]
    if key=="bonds":
        return r["rmsd"]+4.*r["bond"]
    if key=="orientation":
        return r["agreement"]-.0025*r["rmsd"]-.018*r["reflected"]
    return r[key]


def selection(trace, key):
    sign = 1 if key in ("agreement","shape","orientation") else -1
    return max(range(len(trace)), key=lambda i: sign * trace[i]["metric"])


def train(o,task,seed,folder,lock):
    from seal import verify
    if verify()!=lock:raise ValueError("Missing enrollment")
    name=read(CRITERIA)["name"]
    controls = read(CRITERIA)
    budget = round(controls["budgets"][task] * 1.0e9)
    threshold = cadence(task,0,budget)
    objective = controls["selection"][task]
    data = dataset(task)
    rng = np.random.default_rng(seed)
    tr = Unified(o,task,seed)
    samples = data["train"]
    validation = data["val"]
    started = time.perf_counter_ns()
    cache = [(tr.prepare(e),e["X"]) for e in samples]
    intervals=None
    windows={}
    if task=="R1" and Config().window_period:
        from segments import intervals as plan,part,choice
        cfg=Config()
        intervals=plan(task,samples,cfg.window_sizes,cfg.window_rule)
        parents=[signature(e,task) for e in samples]
        counts={str(k):0 for k in (0,*cfg.window_sizes)}
        for e,q in zip(samples,parents,strict=True):
            for span in intervals[q]:
                if (q,span) not in windows:
                    windows[q,span]=tr.prepare(part(e,span))
    val_cache = [tr.prepare(e) for e in validation]
    o.sync()
    prep = time.perf_counter_ns() - started
    total = 0
    last = 0
    best = None
    steps = []
    trace = []
    peaks = []
    reset_peak(o)
    while total < budget:
        index = int(rng.integers(len(cache)))
        b, y = cache[index]
        if intervals is not None:
            parent=parents[index]
            span=choice(index,len(steps),intervals,parent,cfg.window_period)
            counts[str(span[1] if span else 0)]+=1
            if span:
                start,n=span
                b,y=windows[parent,span],y[start:start+n]
        lr = rate(len(steps)+1,total,budget,controls["optimizer"],task)
        tick = time.perf_counter_ns()
        loss = tr.update(b, y, lr)
        o.sync(loss)
        ns = time.perf_counter_ns() - tick
        total += ns
        steps.append([index, ns, lr])
        if total >= threshold:
            threshold = cadence(task,total,budget)
            peaks.append(int(memory(o)))
            moment = time.perf_counter_ns()
            current = tr.snapshot()
            o.sync(current)
            eval_ns=time.perf_counter_ns()-moment
            o.finite(current)
            rows = evaluate(tr, task, validation, val_cache, current)
            observations = [score_selection(s,objective) for s in rows]
            value = float(np.mean(observations))
            trace.append(
                dict(
                    author=AUTHOR,readout_ns=eval_ns,
                    step=len(steps),
                    train_ns=total,
                    metric=value,
                    validation_rmsd=float(np.mean([r["rmsd"] for r in rows]))
                    if task != "D"
                    else None,
                    values=observations,
                    validation=rows,
                    loss=float(loss.item()),
                )
            )
            if selection(trace, objective) == len(trace) - 1:
                best = current
            print(task, name, seed, len(steps), round(total / 1e9, 3), round(value, 7), flush=True)
            reset_peak(o)
    o.finite(best)
    best_idx = selection(trace, objective)
    results = dict(
        author=AUTHOR,
        task=task,
        method=name,
        seed=seed,
        params=tr.params,
        platform=environment(o),
        lock=lock,
        budget_ns=budget,
        training_ns=total,
        prep_ns=prep,
        updates=len(steps),
        step_mean_ms=total / len(steps) / 1e6,
        peak_bytes=max(peaks),
        trace=trace,
        steps=steps,
        best=best_idx,
        best_step=trace[best_idx]["step"],
        criterion=objective,
    )
    if intervals is not None:
        results["intervals"]=dict(plan=intervals,counts=counts)
    from storage import save_weights

    path = folder / "weights.npz"
    save_weights(path, {k: o.numpy(v) for k, v in best.items()})
    results["weights"] = digest(path)
    del cache

    again=evaluate(tr,task,validation,val_cache,best)
    if again!=trace[best_idx]["validation"]:
        raise ArithmeticError("Selected validation score changed")
    del val_cache,windows
    final=dataset(task,include_test=True)["test"]
    blocks=[tr.prepare(e) for e in final]
    for b in (blocks[0],blocks[-1]):tr.predict(b,best)
    result=evaluate(tr,task,final,blocks,best,True)
    results.update(split="test",evaluation=result)
    if task=="D":results["rank_certificate"]=rank_floor(result["rows"],final)
    return results

def rank_floor(rows,examples):
    ranks=set()
    bounds=[]
    margins=[]
    for row,e in zip(rows,examples,strict=True):
        y=e["X"].astype(float)
        d=((y[:,None]-y[None])**2).sum(-1)
        s=np.linalg.svd(d,compute_uv=False)
        ranks.add(int((s>s[0]*1.e-9).sum()))
        floor=float(np.linalg.norm(s[5:])/np.linalg.norm(s))
        bounds.append(floor)
        margins.append(row["scores"]["sq"]-floor)
    return dict(author=AUTHOR,ranks=sorted(ranks),minimum_margin=min(margins),
                below_floor=sum(m< -1.e-10 for m in margins),floor=float(np.mean(bounds)))

def replay(o,record,folder,data):
    from storage import load_weights
    task=record["task"]
    tr=Unified(o,task,record["seed"])
    archive=load_weights(folder/"weights.npz")
    if set(archive)!=set(tr.tr.sizes):raise ValueError("Checkpoint keys")
    if any(v.shape!=tr.tr.sizes[k] or v.dtype!=np.float32 for k,v in archive.items()):
        raise ValueError("Checkpoint dimensions")
    state=o.convert({k:archive[k] for k in tr.tr.sizes})
    o.sync(state)
    for split in ("val","test"):
        examples=data[split]
        blocks=[tr.prepare(e) for e in examples]
        r=evaluate(tr,task,examples,blocks,state,split=="test")
        if split=="val":
            if record["trace"][record["best"]]["validation"]!=r:raise ValueError("Validation replay")
        else:
            for a,b in zip(r["rows"],record["evaluation"]["rows"],strict=True):a["ns"]=b["ns"]
            if r!=record["evaluation"]:raise ValueError("Prediction replay")
    return dict(author=AUTHOR,task=task,seed=record["seed"],validation=len(data["val"]),
                predictions=len(data["test"]),changed=0)
