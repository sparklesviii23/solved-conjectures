# (c) 2026 Vlad-Andrei Pomirleanu
"""Grouped training-fold audit of the statistical offset. Validation data stay separate."""

from bootstrap import start

if __name__ == "__main__":
    start()
from pathlib import Path
import numpy as np
from inputs import dataset, signature, serialize, AUTHOR
from sigma.conditioning import sufficient, estimate
from sigma.observations import prepare
from sigma.loss import calibration


def selected(i, j, values):
    used = set()
    out = []
    for k in np.argsort(-values, kind="stable"):
        if i[k] in used or j[k] in used:
            continue
        used.update((i[k], j[k]))
        out.append(k)
        if len(out) == 3:
            break
    return np.asarray(out, dtype=np.int32)


def check(task):
    sample = dataset(task)["train"]
    records = []
    for e in sample:
        b = prepare(e, task)
        i, j = np.where(np.triu(b["active"], 1))
        x, y = sufficient(b, e["X"])
        key = signature(e, task)
        records.append(
            dict(key=key, x=x, y=y, i=i, j=j, scores=b["score"][i, j], fold=int(key[:7], 16) % 5)
        )
    data = []
    for split in range(5):
        fit = [(r["key"], r["x"], r["y"]) for r in records if r["fold"] != split]
        test = [r for r in records if r["fold"] == split]
        if {s[0] for s in fit} & {s["key"] for s in test}:
            raise ValueError("Repeated input")
        bias = calibration([e for r, e in zip(records, sample, strict=True) if r["fold"] != split])[
            "logit"
        ]
        beta = estimate(fit, bias)
        for r in test:
            ix = selected(r["i"], r["j"], r["scores"])
            jx = selected(r["i"], r["j"], r["x"] @ beta)
            if len(ix) != len(jx):
                raise ValueError("Control size")
            data.append(
                dict(
                    fold=split,
                    key=r["key"],
                    calls=len(ix),
                    uniform=len(ix) * float(r["y"].mean()) if len(r["y"]) else 0.0,
                    base=int(r["y"][ix].sum()),
                    conditional=int(r["y"][jx].sum()),
                )
            )
    return dict(
        records=data,
        summary={a: sum(r[a] for r in data) for a in ("base", "conditional", "calls", "uniform")},
        inputs={k: len({r["key"] for r in data if r[k]}) for k in ("base", "conditional")},
    )


def study():
    return dict(
        author=AUTHOR, split="train", folds=5, groups={k: check(k) for k in ("R1", "Scratch")}
    )


if __name__ == "__main__":
    from seal import LOCK

    path = Path("results/development/conditioning.json")
    result = study()
    if not path.exists() and not LOCK.exists():
        with path.open("x") as f:
            f.write(serialize(result))
    if path.read_text() != serialize(result):
        raise ValueError("Fold metadata")
    for task, v in result["groups"].items():
        print(task, v["summary"], v["inputs"])
