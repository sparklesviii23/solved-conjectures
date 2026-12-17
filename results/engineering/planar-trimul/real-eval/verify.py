"""© 2026 Vlad-Andrei Pomirleanu. Offline checks for the compact evidence tables."""
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent


def read(name):
    return json.loads((ROOT / "results" / (name + ".json")).read_text())


def verify():
    for path, digest in read("source_hashes").items():
        assert hashlib.sha256((ROOT.parent / path).read_bytes()).hexdigest() == digest
    ledger = read("modal_ledger")
    budgets = {1: 3, 2: 4, 3: 3, 6: 3}
    total = Decimal(0)
    for job in ledger["jobs"]:
        cost = Decimal(job["billed_usd"])
        reservation = Decimal(job["reserved_micro_usd"]) / 10**6
        assert cost <= reservation
        phase = job["budget_phase"]
        assert budgets[phase] >= reservation
        budgets[phase] -= cost if phase == 6 else reservation
        assert job["workers"] == 1 and job["retries"] == job["containers_on_exit"] == 0
        assert job["receipt"]["seconds"] < job["timeout"]
        total += cost
    assert min(budgets.values()) >= 0 and ledger["containers"] == 0
    assert 3 - budgets[6] == Decimal(ledger["v6_billed_usd"])
    assert total == Decimal(ledger["billed_usd"]) <= 10
    assert all(read("gate")["checks"].values())
    audit = read("phase1_real_audit")
    assert len(audit["targets"]) == 5
    assert audit["meta"]["flash"]["attention_outputs"] == 60
    for target in audit["targets"].values():
        assert len(target["layers"]) == 48
        for layer in target["layers"].values():
            for cell in layer.values():
                for v in cell.values():
                    if isinstance(v, dict) and "singular_rss" in v:
                        power = [x*x for x in v["singular_rss"]]
                        for r, value in zip(audit["meta"]["ranks"], v["energy"], strict=True):
                            assert abs(sum(power[:r])/sum(power)-value) < 1e-10
    folding = read("phase2_folding")
    assert len(folding["draws"]) == 155 and len(folding["runs"]) == 6
    for target in folding["runs"].values():
        assert len({tuple(a["initial_noise"]) for a in target.values()}) == 1
    for arm, metrics in folding["arms"].items():
        for name, summary in metrics.items():
            values = [d[name] for d in folding["draws"].values() if d["arm"] == arm and d[name] is not None]
            assert len(values) == summary["n"]
            assert abs(sum(values)/len(values) - summary["mean"]) < 1e-10
    bench = read("phase3_benchmark")
    for gpu in ("A100", "L4"):
        rows = bench[gpu]["rows"]
        assert len({(r["method"],r["dtype"],r["n"],r["depth"]) for r in rows}) == 80
        for row in rows:
            if row["status"] == "ok":
                assert len(row["samples"]) == (10 if row["depth"] == 1 else 1)
                assert median(row["samples"]) == row["ms"] and row["gb"] > 0
            else:
                assert row["status"] == "OOM" or row["message"] == "Nonfinite output"
    repeat = [r for device in read("stack_scale").values() for r in device]
    assert len(repeat) == 11 and all(r["scaled"]["finite"] for r in repeat)
    assert sum(not r["unscaled"]["finite"] for r in repeat) == 10
    print(f"Verified 5 audit inputs, 155 structures, 160 benchmark rows and {len(ledger['jobs'])} billing records.")


if __name__ == "__main__":
    verify()
