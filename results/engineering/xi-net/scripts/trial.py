# (c) 2026 Vlad-Andrei Pomirleanu
"""Matched clocks on frozen inputs with a separate host preparation phase."""

import argparse, hashlib, time, json, pickle
from pathlib import Path
import numpy as np
from omega.runtime import load, setup, read, info, memory, reset_peak
from omega.scoring import dmat, score
from xi.training import GraphBank, Step, pack
from xi.observations import host
from xi.loss import prior
from omega.data import observed

AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
XI = "Xi-Net"


def input_digest(e):
    data = b"".join(np.ascontiguousarray(e[k]).tobytes() for k in ("feats", "M", "chords"))
    return hashlib.sha256(data).hexdigest()


def diagnostics(task, x, e):
    if task == "D":
        return {}
    y = e["X"].astype(float)
    y -= y.mean(0)
    z = x.astype(float)
    z -= z.mean(0)
    u, _, v = np.linalg.svd(z.T @ y)
    rot = u @ v
    out = dict(
        orthogonal_rmsd=float(np.sqrt(((z @ rot - y) ** 2).sum(1).mean())),
        reflected=bool(np.linalg.det(rot) < 0),
    )
    if task == "R1":
        out.update(
            input_digest=input_digest(e),
            eligible=int(np.triu(np.ones((len(x), len(x))), 12).sum()),
            called=int(np.triu(dmat(x) < 8.0, 12).sum()),
        )
    return out


class XiRun:
    def __init__(self, o, task, seed, train):
        self.o = o
        self.task = task
        self.tr = Step(o, seed, prior(train))
        self.params = self.tr.params
        self.bank = None
        self.graph = o.device == "cuda"

    def prepare(self, e, train, plaquette=True):
        # The label enters a separate field only after all observations are built.
        b = host(observed(e), self.task, plaquette=plaquette)
        y = e["X"] if train else None
        if self.graph:
            return pack(self.o.xp, b, y, pin=True)
        return b, None if y is None else np.pad(y, ((0, len(b["raw"]) - len(y)), (0, 0))).astype(
            "f"
        )

    def initialize(self, cache, training):
        if self.graph:
            self.bank = GraphBank(self.tr, max(p.data.numel() for p in cache))
            for p in training:
                self.bank.capture(p)
            self.o.sync()

    def update(self, p, lr, record=True):
        if self.graph:
            return self.bank.run(p, lr, record)
        b, y = p
        return self.tr.local_step(self.o.convert(b), self.o.array(y), lr)

    def predict(self, p, record=True, **flags):
        if self.graph:
            if record and not flags:
                return self.bank.run(p)
            self.bank.stage(p)
            b, _ = p.unpack(self.bank.arena)
        else:
            b = self.o.convert(p[0])
        return self.tr.predict(b, **flags)

    def snapshot(self):
        return self.tr.ema.clone() if self.o.is_torch else self.tr.ema

    def restore(self, best):
        if self.o.is_torch:
            self.tr.ema.copy_(best)
        else:
            self.tr.ema = best


class Reference:
    bank = None

    def __init__(self, o, task, seed, name):
        from comparators import Original, PairControl

        self.tr = (
            Original(o, task, seed) if name == "Omega-Net" else PairControl(o, task, seed, name)
        )
        self.o = o
        self.task = task
        self.params = self.tr.params

    def prepare(self, e, train):
        return self.tr.prepare(observed(e)), e["X"] if train else None

    def initialize(self, *args):
        pass

    def update(self, p, lr):
        b, y = p
        return self.tr.update(self.tr.device(b), self.o.array(y), lr)

    def predict(self, p, record=True):
        return self.tr.predict(self.tr.device(p[0]))

    def snapshot(self):
        return self.tr.snapshot(ema=True)

    def restore(self, best):
        self.tr.restore(best)


def evaluate(tr, entries, record=True, store_coordinates=False, **flags):
    out = []
    o = tr.o
    for e, p in entries:
        t = time.perf_counter_ns()
        z = tr.predict(p, record=record, **flags)
        x = o.numpy(z["X"])[: len(e["X"])].copy()
        energy = o.numpy(z["E"]) if "E" in z else np.array([])
        elapsed = time.perf_counter_ns() - t
        row = score(tr.task, x, e)
        if not np.isfinite(list(row.values())).all():
            raise FloatingPointError("Invalid metric")
        row.update(diagnostics(tr.task, x, e))
        if tr.task == "R1":
            row["false_positive"] = row["called"] - row["hits"]
        row.update(energies=energy.tolist(), sheet=int(energy.argmin()) if energy.size else None)
        row.update(N=len(x), latency_ns=elapsed)
        if store_coordinates:
            row["coordinates"] = x.tolist()
        out.append(row)
        del z, x
    return out


def interventions(tr, validation):
    """Use eager evaluation for both arms. Vary one factor on validation only."""
    alternatives = {
        "full": {},
        "no_rescue": {"rescue": False},
        "no_promotion": {"promotion": False},
        "no_cartan": {"cartan_on": False},
        "explicit": {"explicit": True},
    }
    out = {}
    for name, flags in alternatives.items():
        out[name] = evaluate(tr, validation, False, True, **flags)
    out["no_plaquette"] = evaluate(
        tr, [(e, tr.prepare(e, False, False)) for e, _ in validation], False, True
    )
    return out


def data_for(task, scratch):
    if scratch:
        from holdout import check

        check()
        raw = Path(".cache/holdout.pkl").read_bytes()
        meta = read("results/holdout.json")
        if task != "R1" or not meta["overlap"] or hashlib.sha256(raw).hexdigest() != meta["sha256"]:
            raise ValueError("Invalid holdout archive")
        return pickle.loads(raw)
    return load(task)


def run(
    device,
    task,
    seed,
    method=XI,
    scratch=False,
    ablate=False,
    development=0.0,
    synthetic=None,
    calibrate=False,
):
    if calibrate and not development:
        raise ValueError("Specify a development duration")
    if not development:
        from release_gate import verify

        lock = verify()
        if synthetic is not None:
            raise ValueError("Synthetic input is restricted to tests")
    else:
        lock = None
        if scratch:
            raise ValueError("The scratch split is sealed")
    o = setup(device)
    data = data_for(task, scratch) if synthetic is None else synthetic
    spec = read("protocol/design.json")
    rng = np.random.default_rng(seed)
    budget = float(development or spec["budgets"][task])
    marks = min(90.0, budget / 3.0)
    split = "val" if development else "test"
    key = {"R2": "mae", "D": "dist"}.get(task, "agreement")
    start = time.monotonic()
    tr = XiRun(o, task, seed, data["train"]) if method == XI else Reference(o, task, seed, method)

    def rows(name):
        values = data[name]
        if development and not calibrate and name == "val":
            return values[:3]
        if development and not calibrate and synthetic is None and name == "train":
            orders = {}
            for e in values:
                n = len(e["X"])
                orders[max(32, 1 << (n - 1).bit_length())] = e
            return list(orders.values())
        return values

    train = rows("train")
    training = [tr.prepare(e, True) for e in train]
    validation = [(e, tr.prepare(e, False)) for e in rows("val")]
    final = validation if development else [(e, tr.prepare(e, False)) for e in rows("test")]
    staged = time.monotonic()
    cache = training + [p for _, p in validation + final]
    tr.initialize(cache, training)
    ready = time.monotonic()
    current = last = 0
    best = -np.inf
    trace = []
    steps = []
    reset_peak(o)
    while current < budget * 1e9:
        i = int(rng.integers(len(train)))
        lr = float(
            0.001
            * min(1.0, (len(steps) + 1) / 100.0)
            * (0.05 + 0.475 * (1.0 + np.cos(np.pi * current / (budget * 1e9))))
        )
        tick = time.perf_counter_ns()
        value = tr.update(training[i], lr)
        o.sync(value)
        ns = time.perf_counter_ns() - tick
        current += ns
        steps.append((i, ns))
        if current - last >= marks * 1e9 or current >= budget * 1e9:
            last = current
            objective = float(value.item())
            if not np.isfinite(objective):
                raise FloatingPointError("Nonfinite loss")
            if method != XI:
                saved = tr.tr.snapshot()
                tr.restore(tr.snapshot())
            checked = evaluate(tr, validation)
            per_input = [float(r[key]) for r in checked]
            metric = float(np.mean(per_input))
            trace.append(
                dict(
                    step=len(steps),
                    train_ns=current,
                    objective=metric,
                    values=per_input,
                    loss=objective,
                )
            )
            val = metric if key == "agreement" else -metric
            if val > best:
                best = val
                best_step = len(steps)
                state = tr.snapshot()
            if method != XI:
                tr.restore(saved)
                del saved
        del value
    peak = memory(o)
    reserved = o.xp.cuda.max_memory_reserved() if o.device == "cuda" else None
    tr.restore(state)
    result = evaluate(tr, final, True, True)
    probes = interventions(tr, validation) if ablate else {}
    graph = tr.bank
    return dict(
        author=AUTHOR,
        info=info(o),
        task=task,
        model=method,
        holdout=scratch,
        seed=seed,
        params=tr.params,
        lock_sha256=lock,
        train_ns=current,
        budget=budget,
        steps=len(steps),
        orders=[len(e["X"]) for e in train],
        timeline=steps,
        prep_seconds=staged - start,
        warmup_seconds=ready - staged,
        graph_replays=graph.replays if graph else 0,
        graph_count=len(graph.bank) if graph else 0,
        input_bytes=len(graph.arena) if graph else None,
        wall_seconds=time.monotonic() - start,
        split=split,
        peak_bytes=peak,
        reserved_bytes=reserved,
        selection_metric=key,
        validation=trace,
        best_step=best_step,
        validation_controls=probes,
        rows=result,
    )


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("device", choices=("cuda", "cpu", "metal", "mlx"))
    p.add_argument("task", choices=["A", "D", "R1", "R2"])
    p.add_argument("seed", type=int, choices=[0, 1, 2])
    p.add_argument("--method", default=XI, choices=[XI, "Dense", "Pairmixer", "Omega-Net"])
    p.add_argument("--scratch", action="store_true")
    p.add_argument("--ablate", action="store_true")
    p.add_argument("--calibrate", action="store_true")
    p.add_argument("--development", type=float, default=0.0)
    print(json.dumps(run(**vars(p.parse_args())), allow_nan=False))
