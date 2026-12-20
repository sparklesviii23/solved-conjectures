# (c) 2026 Vlad-Andrei Pomirleanu
"""One seed in one process. The test boundary opens after checkpoint selection."""

import time
from dataclasses import replace
import numpy as np
from omega.runtime import info, memory, reset_peak
from omega.scoring import dmat
from plans import SIGMA, OMEGA, PUBLIC, CRITERIA, CALIBRATION, ABLATIONS
from inputs import dataset, signature, read, AUTHOR
from evaluation import score_one, group_by_input, contact_table, class_summary
from sigma.config import Config
from sigma.conditioning import SIZE, sufficient, estimate
from sigma.model import prepare
from sigma.training import Solver
from registered import Original, PairReference
from protect import digest


class Unified:
    def __init__(self, o, task, seed):
        self.o = o
        self.task = task
        self.tr = Solver(o, read(CALIBRATION)["by_task"][task]["logit"], seed)
        self.condition = task in ("R1", "Scratch")
        self.params = self.tr.params + (SIZE if self.condition else 0)

    def estimate(self, cache, examples):
        samples = [
            (signature(e, self.task), *sufficient(b, y))
            for (b, y), e in zip(cache, examples, strict=True)
        ]
        self.tr.offset = self.o.array(estimate(samples, self.tr.prior))

    def prepare(self, e, variant="full"):
        cfg = Config()
        mapping = {
            "raw": "cooperative",
            "no_faces": "faces",
            "no_screw": "screw",
            "sheet_zero": "cavity",
        }
        if variant in mapping:
            cfg = replace(cfg, **{mapping[variant]: False})
        elif variant != "full":
            raise ValueError("Invalid variant")
        return prepare(e, self.task, cfg)

    def update(self, b, y, rate):
        return self.tr.update(self.o.convert(b), self.o.array(y), rate)

    def snapshot(self):
        state = self.tr.unravel(self.tr.ema)
        if self.condition:
            state["offset"] = (
                self.tr.offset if self.tr.offset is not None else self.o.zeros((SIZE,))
            )
        return state

    def predict(self, b, w):
        o = self.o
        from sigma.model import forward

        result = forward(o, w, o.convert(b), self.tr.prior)
        o.finite(result)
        aux = {}
        if "E" in result:
            energy = o.numpy(result["E"])
            aux.update(energy=energy.tolist(), sheet=int(np.argmin(energy)))
        if "order" in result:
            idx = o.numpy(result["order"])
            i, j = np.where(np.triu(idx > 0, 1))
            edges = np.column_stack((i, j))[np.argsort(idx[i, j])]
            aux.update(choices=edges.tolist(), shortlisted=int(b["active"].sum() // 2))
        return o.numpy(result["X"]).copy(), aux


def method(o, task, name, seed):
    if name == SIGMA:
        return Unified(o, task, seed)
    if name == OMEGA:
        return Original(o, task, seed)
    return PairReference(o, task, seed, name)


def rate(step, t, budget, s):
    warm = min(1.0, step / s["warmup_steps"])
    minimum = s["final_fraction"]
    decay = minimum + 0.5 * (1.0 - minimum) * (1.0 + np.cos(np.pi * t / budget))
    return float(s["peak_rate"] * warm * decay)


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
    return result


def selection(trace, key):
    sign = 1 if key == "agreement" else -1
    return max(range(len(trace)), key=lambda i: sign * trace[i]["metric"])


def train(o, task, name, seed, folder, lock, dev=None):
    if name != SIGMA and task not in PUBLIC:
        raise ValueError("Archived family")
    controls = read(CRITERIA)
    budget = round((dev or controls["budgets"][task]) * 1.0e9)
    threshold = min(controls["max_interval"] * 10**9, budget // controls["minimum_marks"])
    objective = controls["selection"][task]
    data = dataset(task)
    rng = np.random.default_rng(seed)
    tr = method(o, task, name, seed)
    samples = data["train"]
    validation = data["val"]
    started = time.perf_counter_ns()
    dense = name in ("Dense", "Pairmixer")
    cache = [(tr.prepare(e), dmat(e["X"]).astype("f") if dense else e["X"]) for e in samples]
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
        lr = rate(len(steps) + 1, total, budget, controls["optimizer"])
        tick = time.perf_counter_ns()
        if not steps and name == SIGMA and tr.condition:
            tr.estimate(cache, samples)
        loss = tr.update(b, y, lr)
        o.sync(loss)
        ns = time.perf_counter_ns() - tick
        total += ns
        steps.append([index, ns])
        if total - last >= threshold or total >= budget:
            last = total
            peaks.append(int(memory(o)))
            current = tr.snapshot()
            o.finite(current)
            rows = evaluate(tr, task, validation, val_cache, current)
            observations = [s[objective] for s in rows]
            value = float(np.mean(observations))
            trace.append(
                dict(
                    step=len(steps),
                    train_ns=total,
                    metric=value,
                    values=observations,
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
    from seal import save_weights

    path = folder / "weights.npz"
    save_weights(path, {k: o.numpy(v) for k, v in best.items()})
    results["weights"] = digest(path)
    del cache
    if name == SIGMA and task in ("R1", "Scratch"):
        validation_results = {}
        for variant in ABLATIONS:
            blocks = (
                val_cache if variant == "full" else [tr.prepare(e, variant) for e in validation]
            )
            validation_results[variant] = evaluate(tr, task, validation, blocks, best, True)
        results.update(ablations=validation_results)
        if validation_results["full"]["mean"][objective] != trace[best_idx]["metric"]:
            raise ValueError("Selected validation score changed")
    del val_cache
    final = validation if dev else dataset(task, include_test=True)["test"]
    blocks = [tr.prepare(e) for e in final]
    for b in (blocks[0], blocks[-1]):
        tr.predict(b, best)
    report = evaluate(tr, task, final, blocks, best, True)
    results.update(split="val" if dev else "test", evaluation=report)
    return results
