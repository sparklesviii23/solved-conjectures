"""Verify the separate numerical revision without changing any benchmark decision."""

import hashlib
import re
from datetime import datetime

from collect import ROOT, check_parity, read, require
from lock import digest, verify
from revision import (
    FAILED,
    HOST,
    JOBS,
    LOCAL,
    ORIGINAL,
    REPLAYS,
    VERSION,
    check,
    files,
    previous,
    prior,
)
from revision import ROOT as SUPPLEMENT


def time(value):
    return datetime.fromisoformat(value).timestamp()


def backend(info, host, engine):
    device = {
        "cpu": "CPU",
        "mlx": "CPU",
        "metal": "Apple M4 Pro",
        "cuda": "NVIDIA L4" if host == "L4" else "NVIDIA A100",
    }[engine]
    require(info["precision"] == "FP32" and info["device"].startswith(device), "device " + engine)
    require(
        info["backend"] == ("mlx" if engine in ("mlx", "metal") else "torch"), "backend " + engine
    )


def word(d, host, engine):
    backend(d["info"], host, engine)
    require(d["word"] == 1 and d["bits"] == 30 and d["exponent"] == -148, "least subnormal")
    target = 1 << (d["bits"] - d["exponent"] - 149)
    return dict(**d, expected=target, passed=(d["code"] == target and d["output_word"] == 1))


def revision(accept, partial):
    if partial and not all((ROOT / x / "after.json").exists() for x in (HOST, *JOBS)):
        return None
    stamp = check()
    locked = read(LOCAL / "before.json")
    original = read(ORIGINAL / "after.json")
    require(time(original["utc"]) < time(locked["utc"]), "post-benchmark revision")
    prev = read(SUPPLEMENT / "witness.json")
    require(
        prev["original"] == verify() and set(prev["rows"]) == {"cpu", "mlx", "metal"},
        "witness sources",
    )
    observed = {k: word(v, "M4", k) for k, v in prev["rows"].items()}
    reference = dict(lock_sha256=stamp, references=read(LOCAL / "inputs.json"))
    source = {
        p: hashlib.sha256(body).hexdigest()
        for p, body in files().items()
        if p.startswith("src/omega/") and p.endswith(".py")
    }
    ledger = read(ROOT / "modal_ledger.json")
    tests, witnesses = {}, {}
    checks = {k: {} for k in REPLAYS}
    earlier = time(locked["utc"])
    for hw, name in zip(("M4", "L4", "A100"), (HOST, *JOBS), strict=True):
        folder = ROOT / name
        plan = read(SUPPLEMENT / (("locked-m4" if name == HOST else name) + ".json"))
        require(read(folder / "plan.json") == plan, "revision plan " + name)
        require(read(folder / "source.json") == source, "revision sources " + name)
        require(read(folder / "manifest.json") == reference, "bundled inputs " + name)
        after = read(folder / "after.json")
        end = time(after["utc"])
        require(
            after["protected"] == locked["protected"] == original["protected"]
            and after["lock_sha256"] == digest(folder / "after.sha256") == stamp
            and earlier < end,
            "revision source and timing " + name,
        )
        if name != HOST:
            job = next(j for j in ledger["jobs"] if j.get("phase") == name)
            require(
                earlier < job["start_ns"] / 1e9 < job["end_ns"] / 1e9 < end, "revision job interval"
            )
        earlier = end
        for key, args, seconds in plan["commands"]:
            row = read(folder / (key + ".json"))
            require(
                row["key"] == key
                and row["status"] == "complete"
                and 0 < row["duration_ns"] <= seconds * 1e9,
                "revision run " + key,
            )
            if args[0] == "pytest":
                count = re.search(r"(\d+) passed in", row["output"])
                require(
                    count
                    and not re.search(r"\d+ (?:failed|skipped|xfailed|errors?)", row["output"]),
                    "complete revision suite",
                )
                tests[hw + "/" + args[3]] = int(count[1])
                continue
            data = row["payload"]
            engine = args[1]
            if key.startswith("word_"):
                witnesses[hw + "/" + engine] = word(data, hw, engine)
                continue
            backend(data["info"], hw, engine)
            cohort = key.removeprefix("cpu_")
            target = "locked-fit-m4" if cohort.startswith("fit_") else "locked-m4"
            baseline = read(ROOT / target / (cohort.removeprefix("fit_") + ".json"))["payload"]
            label = "CPU" if engine == "cpu" else hw
            checks[cohort][label] = check_parity(data, accept, baseline)
    engines = {"M4/cpu", "M4/mlx", "M4/metal", "L4/cuda", "A100/cuda"}
    require(
        engines == tests.keys() == witnesses.keys() and len(set(tests.values())) == 1,
        "revision coverage",
    )
    require(
        all(set(v) == {"CPU", "M4", "L4", "A100"} for v in checks.values()), "revision cross checks"
    )
    log = read(FAILED / "tests_metal.json")["error"]
    attempt = re.search(r"(\d+) failed, (\d+) passed", log)
    require(attempt, "prior test totals")
    return dict(
        attempt=dict(
            version=prior.VERSION, lock=previous(), failed=int(attempt[1]), passed=int(attempt[2])
        ),
        version=VERSION,
        lock=stamp,
        before=observed,
        after=witnesses,
        tests=tests,
        comparisons=checks,
        nonzero_subnormals=2 * ((1 << 23) - 1),
    )


def render(doc, s):
    from report import DEVICE, integer, number, pairs, yes

    revision = s["precision"]
    if revision is None:
        return
    doc.add("## Full-exponent correction")
    first = revision["before"]["cpu"]
    doc.add(
        f"The smallest positive FP32 input has bit pattern {first['word']}. "
        f"The common exponent was {first['exponent']}. At {first['bits']} bits the required code was {integer(first['expected'])}. "
        f"The benchmarked CPU path produced {integer(first['code'])}. Its decoded bit pattern was {first['output_word']}. "
        "The shift bound was too small for blocks of subnormal values. "
        "The reversible state sets a lower limit on the exponent. The reduction of unrestricted input blocks has no such limit."
    )
    attempt = revision["attempt"]
    doc.add(
        f"Version {attempt['version']} passed {attempt['passed']} Metal tests and failed {attempt['failed']}. "
        "The scalar input had no array index. The kernel could not compile for the scalar sum. "
        "The [failed run](precision/attempt/tests_metal.json) and its source manifest remain available. "
        "The next revision passes a one-element array to the kernel and restores the scalar shape."
    )
    doc.add(
        f"Version {revision['version']} uses the full shift range. It constructs small output values from their bit fields. "
        f"The separate implementation lock is `{revision['lock']}`. "
        "This check followed the benchmark runs. All training scores and performance charts refer to the first implementation. "
        "There is no timing claim for the revision."
    )
    rows = []
    for group, records in (("Original", revision["before"]), ("Revised", revision["after"])):
        for path, data in records.items():
            label = path if "/" in path else "M4/" + path
            rows.append(
                [
                    group,
                    label,
                    integer(data["code"]),
                    data["output_word"],
                    yes(data["passed"]),
                    revision["tests"].get(label, "—") if group == "Revised" else "—",
                ]
            )
    doc.table(
        ["Version", "Execution", "Integer code", "Output bits", "Least input", "Revision tests"],
        rows,
    )
    doc.add(
        f"The new tests cover all {integer(revision['nonzero_subnormals'])} nonzero subnormal bit patterns on each execution path. "
        "Each group uses one leading-bit position. Other controls use mixed exponents, ties, signed cancellation, "
        "repeated indices and a carry into the smallest normal number. The [test code](precision/test_grid.py) uses a separate integer calculation."
    )
    doc.add("### Replay against the original Metal arrays")
    doc.add(
        "Both input groups use the same stored validation examples. The replay compares every saved output and every parameter derivative. "
        "Each comparison uses the original weight digest. The exact column counts matches to all reference bytes. "
        "The repeat column counts cases with equal bytes within an execution path. "
        "The last column counts cases that met the original relative limits and the discrete equality checks."
    )
    table, failures = [], []
    for label, fitted in (("Initial", False), ("Fitted", True)):
        for device in ("M4", "CPU", "L4", "A100"):
            cases = [
                (key, n, r)
                for key, paths in revision["comparisons"].items()
                if key.startswith("fit_") == fitted
                for n, r in paths[device]["rows"].items()
            ]
            entries = [r for key, n, r in cases]
            table.append(
                [
                    label,
                    DEVICE[device],
                    len(entries),
                    sum(v["cross_identical"] for v in entries),
                    sum(v["identical"] for v in entries),
                    number(max(v["max_output"] for v in entries), 8),
                    number(max(v["max_gradient"] for v in entries), 8),
                    sum(v["strict"] for v in entries),
                ]
            )
            for key, n, r in cases:
                if not r["strict"] or not r["identical"]:
                    failures.append(
                        [
                            key,
                            DEVICE[device],
                            integer(int(n)),
                            yes(r["identical"]),
                            pairs(r["failed_outputs"]) or "—",
                            pairs(r["failed_gradients"]) or "—",
                        ]
                    )
    doc.table(
        [
            "Weights",
            "Device",
            "Cases",
            "Exact",
            "Repeat",
            "Max output",
            "Max derivative",
            "Strict passes",
        ],
        table,
    )
    if failures:
        doc.table(
            ["Input set", "Device", "Order", "Repeat", "Failed outputs", "Failed derivatives"],
            failures,
        )
    doc.add(
        "[Input digests](precision/release/inputs.json) · [Local measurements](results/locked-grid-m4/plan.json) · "
        "[L4 plan](precision/locked-grid-l4.json) · [A100 plan](precision/locked-grid-a100.json) · "
        "[Export and replay](README.md#use-the-full-exponent-revision)"
    )
