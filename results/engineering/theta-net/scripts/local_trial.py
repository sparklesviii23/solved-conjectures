# (c) 2026 Vlad-Andrei Pomirleanu
"""One seed in one process. The test boundary opens after checkpoint selection."""

import time
from dataclasses import replace
import numpy as np
from omega.runtime import info, memory, reset_peak
from omega.scoring import dmat
from register import THETA, PUBLIC, CRITERIA, CALIBRATION, ABLATIONS, cadence
from inputs import dataset, signature, read, AUTHOR
from evaluation import score_one, group_by_input, contact_table, class_summary
from theta.config import Config
from theta.model import prepare
from theta.training import Solver
from protect import digest


class Unified:
    def __init__(self, o, task, seed):
        self.o = o
        self.task = task
        self.tr = Solver(o, read(CALIBRATION)["by_task"][task]["logit"], seed)
        self.params = self.tr.params

    def prepare(self, e, variant="full"):
        mapping = {
            "full": {},
            "no_weld": dict(coaxial=False),
            "matrix": dict(dipoles=False),
            "no_flank": dict(flank=0.),
            "flat": dict(local_pivots=0),
            "sheet_zero": dict(cavity=False),
        }
        cfg = replace(Config(),**mapping[variant])
        return prepare(e, self.task, cfg)

    def update(self, b, y, rate):
        return self.tr.update(self.o.convert(b), self.o.array(y), rate)

    def snapshot(self):
        state = self.tr.unravel(self.tr.ema)
        return state

    def predict(self, b, w):
        o = self.o
        from theta.model import forward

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


def method(o, task, name, seed):
    if name == THETA:
        return Unified(o, task, seed)
    raise ValueError("Reference fits are closed")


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
                source=signature(e, task),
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
    result = dict(rows=items, mean=class_summary(items))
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


def train(o, task, name, seed, folder, lock, dev=None):
    if name != THETA and task not in PUBLIC:
        raise ValueError("Archived family")
    controls = read(CRITERIA)
    budget = round((dev or controls["budgets"][task]) * 1.0e9)
    threshold = cadence(task,0,budget)
    objective = controls["selection"][task]
    data = dataset(task)
    rng = np.random.default_rng(seed)
    tr = method(o, task, name, seed)
    samples = data["train"]
    validation = data["val"]
    started = time.perf_counter_ns()
    cache = [(tr.prepare(e),e["X"]) for e in samples]
    intervals=None
    windows={}
    if task=="R1" and name==THETA and Config().window_period:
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
        steps.append([index, ns])
        if total >= threshold:
            threshold = cadence(task,total,budget)
            peaks.append(int(memory(o)))
            current = tr.snapshot()
            o.finite(current)
            rows = evaluate(tr, task, validation, val_cache, current)
            observations = [score_selection(s,objective) for s in rows]
            value = float(np.mean(observations))
            trace.append(
                dict(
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
        info=info(o),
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
    from seal import save_weights

    path = folder / "weights.npz"
    save_weights(path, {k: o.numpy(v) for k, v in best.items()})
    results["weights"] = digest(path)
    del cache
    if name == THETA and task in ("R1", "Scratch"):
        validation_results = {}
        for variant in ABLATIONS:
            blocks = (
                val_cache if variant == "full" else [tr.prepare(e, variant) for e in validation]
            )
            validation_results[variant] = evaluate(tr, task, validation, blocks, best, True)
        results.update(validation_ablations=validation_results)
        if [item["scores"] for item in validation_results["full"]["rows"]] != trace[best_idx]["validation"]:
            raise ValueError("Selected validation score changed")
    del val_cache
    final = validation if dev else dataset(task, include_test=True)["test"]
    blocks = [tr.prepare(e) for e in final]
    for b in (blocks[0], blocks[-1]):
        tr.predict(b, best)
    report = evaluate(tr, task, final, blocks, best, True)
    results.update(split="val" if dev else "test", evaluation=report)
    if task in ("R1","Scratch"):
        results["ablations"] = {"full":report}
        for variant in ABLATIONS[1:]:
            alt = [tr.prepare(e,variant) for e in final]
            results["ablations"][variant] = evaluate(tr,task,final,alt,best,True)
    return results
