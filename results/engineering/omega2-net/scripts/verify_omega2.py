# (c) 2026 Vlad-Andrei Pomirleanu
import json, re, sys
from pathlib import Path
from decimal import Decimal
import numpy as np
from gate import dense
from protect import check, digest, old


def read(path):
    return json.loads(Path(path).read_text())


def require(condition):
    if not condition:
        raise ValueError("Invalid evidence")


def verify_matrix(record, ref):
    z = np.asarray(record["matrix"])
    mass = np.asarray(record["mass"])
    require(z.shape == ref.shape and mass.shape == (len(z),))
    error = float(abs(z - ref).max())
    require(error < 1e-6 and np.max(abs(mass - z.sum(1))) < 1e-6)
    return error, max(float(mass.max()), float(z.sum(1).max()))


def build():
    require(check() == read("results/start.json") == read("results/end.json"))
    billing = read("results/modal_ledger.json")
    from account import verify as account

    history = read("protocol/previous.json")
    require(history == read(old / "results/modal_ledger.json"))
    prior, additional, reserved = account(billing, history)
    amount = prior + additional
    lines = [
        "# Ω²-Net numerical preflight",
        "",
        "(c) 2026 Vlad-Andrei Pomirleanu",
        "",
        "The primary operator uses four scaling rounds and a symmetric capacity projection. The uncapped map failed the capacity limit. The [integer interval certificate](tests/test_certificate.py) bounds row 6 above 0.5198 for capacity 0.5. The [derivation](MATHEMATICS_OMEGA2.md) describes the two dense references.",
        "",
        "| Engine | Kernel | Max. absolute entry error | Maximum row mass | Capacity |",
        "|---|---|---:|---:|---|",
    ]
    piv = None
    for engine in ("cpu", "mlx", "metal"):
        data = read("results/gate_" + engine + ".json")
        for prefix, count in [("", 85), ("operators_", 9)]:
            require(
                str(count) + " passed in" in Path("results/" + prefix + engine + ".log").read_text()
            )
        if piv is None:
            piv = data["pivots"]
        require(piv == data["pivots"] and set(piv) == set(map(str, [16, 45, 52, 56, 57, 128])))
        for n, ids in piv.items():
            require(
                len(set(ids)) == len(ids) == min(24, int(n)) and min(ids) >= 0 and max(ids) < int(n)
            )
        for name, ref in zip(("literal", "corrected"), dense()):
            err, mass = verify_matrix(data[name], ref)
            if name == "corrected":
                require(mass <= 0.500001)
            verdict = "PASS" if mass <= 0.500001 else "FAIL"
            lines.append(f"| {engine} | {name} | {err:.10f} | {mass:.10f} | {verdict} |")
    lines += [
        "",
        "Each local path passed the 85 original tests and nine component and certificate tests. Pivot indices matched across the three paths on six inputs. The model padding test compares outputs and derivatives at four orders.",
        "",
        "The table applies to the factorization only. Model checks use separate records.",
        "",
        f"The 558 distributed files, 101 legacy files and four data archives matched at both checks. Posted expenditure was USD {amount}. New charges were USD {additional}. Open reservations were USD {reserved}. The final container count was zero.",
    ]
    from phase import evaluate

    devices = read("protocol/qualified.json")
    lines += [
        "",
        "## Numerical qualification",
        "",
        "Each row uses six cases at each checkpoint. The reference is Metal. The error is the largest relative maximum norm across individual arrays. Each case must reproduce the same bytes in two further executions.",
        "",
        "| Path | Capped entry error | Padding error | Initial passes | Initial maximum | Fitted passes | Fitted maximum | Verdict |",
        "|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for key, label in devices.items():
        if key not in ("cpu", "metal", "mlx") and not Path("results", key, "fitted.json").exists():
            lines.append(f"| {label} | — | — | — | — | — | — | Pending |")
            continue
        d = evaluate(key)
        row = [label, format(d["corrected"]["entry"], ".9g"), format(d["padding"], ".9g")]
        for mode in ("initial", "fitted"):
            row.extend(
                [
                    str(sum(r["passed"] for r in d[mode])),
                    format(max(max(r["outputs"], r["gradients"]) for r in d[mode]), ".9g"),
                ]
            )
        lines.append("| " + " | ".join(row + ["PASS" if d["passed"] else "FAIL"]) + " |")
    import statistics

    lines += [
        "",
        "## Development trials",
        "",
        "These trials used the earlier fitted weights. Each row gives the worst relative derivative error over six cases. The final trial used ordered products for tree transport. Its fitted failure remains in the record. The current fit repeats the same update schedule with ordered products.",
        "",
        "| L4 record | Initial maximum | Fitted maximum |",
        "|---|---:|---:|",
    ]
    for folder in ("preflight-l4", "reduction-l4", "rotation-l4", "rows-l4", "product-l4"):
        vals = []
        for mode in ("initial", "fitted"):
            data = read(Path("results", folder, mode + ".json"))["payload"]
            require(len(data) == 6)
            vals.append(max(max(r["gradients"].values()) for r in data.values()))
        lines.append(f"| {folder} | {vals[0]:.9g} | {vals[1]:.9g} |")
    lines += [
        "",
        "## Graph timing",
        "",
        "The clock includes the objective and derivatives. It excludes the optimizer. Each entry gives the median duration in milliseconds.",
        "",
        "| Record | Order | Eager | Replay | Maximum absolute difference |",
        "|---|---:|---:|---:|---:|",
    ]
    for folder in dict.fromkeys(["product-l4", *devices]):
        path = Path("results", folder, "capture.json")
        if not path.exists():
            continue
        for r in read(path)["payload"]:
            lines.append(
                f"| {folder} | {r['n']} | {statistics.median(r['eager']):.3f} | {statistics.median(r['graph']):.3f} | {r['max_abs']:.8g} |"
            )
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    text = build()
    if Path("results/omega2_code_lock/sha256_before_runs.txt").exists():
        from measure import report as summarize

        text += summarize("--write" in sys.argv)
    report = Path("RESULTS_OMEGA2.md")
    if "--write" in sys.argv:
        report.write_text(text)
    require(report.read_text() == text)
    for p in Path(".").rglob("*"):
        if ".cache" in p.parts:
            continue
        if p.suffix in (".md", ".py", ".json", ".log", ".toml", ".txt", ".sha256"):
            require(not re.search(read("scan.json")["pattern"], p.read_text()))
    print("Preflight evidence verified")
