# (c) 2026 Vlad-Andrei Pomirleanu
"""Check all development receipts and rebuild held-fold statistics."""

from pathlib import Path
import re
from inputs import AUTHOR, read, serialize
from protect import digest
from evidence import require
from grouping import grouped
from pilot_chains import pooled
from register import CRITERIA

BASE = Path("results/development")


def compare(summary, ref):
    scores = {}
    for task, by in summary.items():
        scores[task] = {}
        for key, z in by.items():
            r = ref[task][key]
            scores[task][key] = {
                k: ((z[k] or 0.0) - (r[k] or 0.0))
                for k in ("precision", "recall", "rmsd", "agreement", "reflected", "f1")
            }
    return scores


def study():
    ids = {
        t: {
            r["key"]: (r["fold"], r["n"], len(r["entries"]))
            for p in ("train", "val")
            for r in grouped(t, p)
        }
        for t in ("R1", "Scratch")
    }
    items = {}

    criteria = read(CRITERIA)
    for path in sorted(BASE.glob("*.json")):
        d = read(path)
        key = path.stem
        require(
            d["experiment"] == key
            and d["author"] == AUTHOR
            and d["split"] == "train/val"
            and d["host"] == "local"
        )
        require(
            path.read_text() == serialize(d)
            and d["network_disabled"] is True
            and d["charge_usd"] == 0
        )
        require(
            0 < d["rss"] <= criteria["active_bytes"] and re.fullmatch("[0-9a-f]{64}", d["source"])
        )
        item = dict(sha256=digest(path), time_ns=d["time_ns"], source=d["source"])
        if "comparisons" in d:
            c = d["comparisons"]
            item.update(
                count=len(c),
                failed=sum(not a["passed"] for a in c),
                value=max(a["output"] for a in c),
                gradient=max(a["gradient"] for a in c),
            )
        if "selected" in d and "trace" in d:
            trace = d["trace"]
            best = max(trace, key=lambda z: z["agreement"])
            require(best["step"] == d["selected"], "Agreement selection")
            if "training_ns" in d:
                dt = [t for _, t in d["steps"]]
                require(sum(dt) == d["training_ns"] >= d["budget_ns"] > sum(dt[:-1]))
                count = len(dt)
            else:
                count = d["steps"]
            item.update(
                count=count, best=best, alpha=d["config"]["alpha"], tether=d["config"]["tether"]
            )
        if "tasks" in d and key.startswith("chain_"):
            item.update(folds={})
            for t, group in d["tasks"].items():
                item["folds"][t] = {}
                if "rows" in group:
                    group = {"full": group}
                for label, result in group.items():
                    rows = result["rows"]
                    for r in rows:
                        require(
                            ids[t][r["key"]] == (r["fold"], r["n"], r["entries"]), "Fold assignment"
                        )
                    labels = {(x["key"], x.get("seed", 0)) for x in rows}
                    require(len(labels) == len(rows), "Duplicate digest")
                    cells = {}
                    for part in ("short", "medium", "val"):
                        sample = [
                            r
                            for r in rows
                            if part
                            == ("val" if r["fold"] == -1 else "short" if r["n"] <= 85 else "medium")
                        ]
                        actual = pooled(sample)
                        require(actual == result["summary"][part], "Pooled calibration")
                        if actual is not None:
                            cells[part] = {
                                k: actual[k]
                                for k in (
                                    "cases",
                                    "hits",
                                    "calls",
                                    "uniform_hits",
                                    "precision",
                                    "recall",
                                    "f1",
                                    "rmsd",
                                    "agreement",
                                    "reflected",
                                )
                            }
                    item["folds"][t][label] = cells
        items[key] = item

    evidence = read(BASE / "audit02.json")["tables"]
    diagnostic = []
    for t, b in evidence.items():
        require({r["key"] for r in b["groups"]} == set(ids[t]), "Mode sample register")
        for r in b["groups"]:
            if r["n"] >= 64:
                diagnostic.append(r)
    minimum = min(q["rank"] for q in diagnostic)
    row_minimum = min(q["row_rank"] for q in diagnostic)
    error = max(q["mass_error"] for q in diagnostic)
    require(
        min(minimum, row_minimum) >= criteria["gates"]["rank_min"] and error < 2.0e-6, "Mode field"
    )
    design = criteria["development"]
    records = [read(BASE / (design[k] + ".json")) for k in ("paired", "control")]
    require(records[0]["steps"] == records[1]["steps"] and records[0]["steps"] > 0)
    require(records[0]["settings"]["full"] == criteria["config"], "Development settings")
    observed = {}
    for task in ids:
        observed[task] = {}
        for part in ("short", "medium", "val"):
            a, b = (r["tasks"][task]["full"]["summary"][part] for r in records)
            observed[task][part] = {
                key: (
                    (a[key] or 0.0) > (b[key] or 0.0)
                    if key in ("precision", "recall")
                    else a[key] < b[key]
                )
                for key in ("precision", "recall", "rmsd", "reflected")
            }
    for d in records:
        for t in ids:
            rows = d["tasks"][t]["full"]["rows"]
            require({r["key"] for r in rows} == set(ids[t]), "Missing comparison fold")
    fields = dict(
        inputs=len(diagnostic),
        rank=minimum,
        row_rank=row_minimum,
        mass_error=error,
        updates=records[0]["steps"],
        improvement=observed,
    )
    return dict(
        fields=fields,
        pilots=items,
        folds={
            t: {
                str(i): [
                    sum(f == i and (n <= 85) == small for f, n, _ in v.values())
                    for small in (True, False)
                ]
                for i in (-1, 0, 1, 2, 3, 4)
            }
            for t, v in ids.items()
        },
    )
