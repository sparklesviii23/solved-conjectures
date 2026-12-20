# (c) 2026 Vlad-Andrei Pomirleanu
"""Fault injection against the same validators used by the release replay."""

from copy import deepcopy
from pathlib import Path
import math
from inputs import dataset, read
from plans import PREFIX, CRITERIA
from capcheck import dense
from evidence import require, verify_matrix, hinge_values, scrambling, tensor_certificate, archive
from records import receipt, check_trace, check_weights, verify_row, verify_table, scale_row


def audit(root, where=PREFIX, phase=Path("results/phase")):
    tests = []
    c = read(CRITERIA)
    key = "R1_Sigma-Net_2"
    r = read(where / key / "result.json")
    s = read(where / "scale_32768/result.json")
    ref = read(phase / "evidence_metal.json")
    data = dataset("R1")

    def exercise(fn, source, cases):
        fn(source)
        for label, route, replacement in cases:
            modified = deepcopy(source)
            leaf = modified
            for k in route[:-1]:
                leaf = leaf[k]
            old = leaf[route[-1]]
            v = replacement(old) if callable(replacement) else replacement
            if not hasattr(old, "shape") and old == v:
                raise AssertionError(label + " did not change")
            leaf[route[-1]] = v
            try:
                fn(modified)
            except ValueError:
                tests.append(label)
            else:
                raise AssertionError("Undetected fault in " + label)

    exercise(
        lambda q: receipt(q, key, root, c, 0),
        r,
        [
            ("Incorrect owner", ["author"], ""),
            ("Inventory substitution", ["lock"], "f" * 64),
            ("Different local device", ["info", "device"], "CPU"),
            ("Reduced precision", ["info", "precision"], "FP16"),
            ("Corrupted scalar count", ["params"], lambda n: n + 1),
            ("Schedule substitution", ["receipt", "job"], "scale_256"),
            ("Invalid charge", ["receipt", "charge_usd"], 1),
            ("Missing local guard", ["receipt", "deny_network"], False),
            ("Unexpected network event", ["receipt", "blocked_events"], 1),
            ("Process attribution", ["receipt", "pid"], -1),
            ("Reversed interval", ["receipt", "end_ns"], 1),
            ("Resident overrun", ["receipt", "rss_peak"], c["active_bytes"] + 1),
            ("Incorrect allocation limit", ["receipt", "memory_limit"], c["active_bytes"] * 2),
            ("Incorrect cache limit", ["receipt", "cache_cap"], c["cache_bytes"] + 1),
            ("Missing watchdog", ["receipt", "watch_seconds"], 0.0),
        ],
    )
    exercise(
        lambda q: receipt(q, key, root, c, r["receipt"]["start_ns"]),
        r,
        [("Concurrent process", ["receipt", "start_ns"], lambda n: n - 1)],
    )
    exercise(
        lambda q: check_trace(q, key, c, len(data["train"]), len(data["val"])),
        r,
        [
            ("Unregistered seed", ["seed"], 42),
            ("Budget changed", ["budget_ns"], lambda x: x - 1),
            ("Short clock", ["training_ns"], 0),
            ("Wrong selection metric", ["criterion"], "dist"),
            ("Update count", ["updates"], lambda n: n + 1),
            ("Sample substitution", ["steps", 0, 0], lambda x: (x + 1) % len(data["train"])),
            ("Negative duration", ["steps", 0, 1], -1),
            ("Validation timing", ["trace", 0, "train_ns"], 1),
            ("Validation sample omitted", ["trace", 0, "values"], lambda v: v[1:]),
            ("Nonfinite loss", ["trace", 0, "loss"], float("nan")),
            ("Invalid mean", ["trace", 0, "metric"], lambda x: x + 1),
            ("Wrong selected step", ["best_step"], 0),
            ("Wrong checkpoint", ["best"], -1),
        ],
    )
    exercise(
        lambda q: check_weights(q, where / key / "weights.npz"),
        r,
        [("Different weight digest", ["weights"], "0" * 64)],
    )
    view = r["ablations"]["full"]
    exercise(
        lambda q: verify_row(q, data["val"][0], "R1", "Sigma-Net", "full"),
        view["rows"][0],
        [
            ("Order mismatch", ["n"], 0),
            ("Different source", ["source"], ""),
            ("Zero latency", ["ns"], 0),
            ("Coordinate displacement", ["coordinates", 0, 0], lambda x: x + 10.0),
            ("Nonfinite coordinate", ["coordinates", 1, 1], float("inf")),
            ("Altered alignment", ["scores", "rmsd"], lambda x: x + 0.01),
            ("False reflection", ["scores", "reflected"], lambda q: not q),
            ("Extra contact", ["scores", "hits"], lambda x: x + 1),
            ("Contact support", ["aux", "choices"], [[1, 2]]),
            ("Wrong energy minimum", ["aux", "sheet"], lambda q: (q + 1) % 4),
            ("Nonfinite energy", ["aux", "energy", 0], float("nan")),
        ],
    )
    exercise(
        lambda q: verify_table(q, data["val"], "R1", "Sigma-Net"),
        view,
        [
            ("Omitted example", ["rows"], lambda v: v[:-1]),
            ("Altered bond metric", ["mean", "bond"], lambda q: q + 0.1),
            ("Extra false positive", ["contacts", "fp"], lambda q: q + 1),
            ("False uniform count", ["contacts", "uniform_hits"], -1),
            ("Grouped denominator", ["grouped", "pairs"], -1),
            ("Missing input group", ["groups"], lambda v: v[:-1]),
        ],
    )
    exercise(
        lambda q: scale_row(q, "scale_32768", c),
        s,
        [
            ("Scale status", ["status"], "unknown"),
            ("Wrong graph order", ["n"], 16000),
            ("Truncated support", ["slots"], 1),
            ("Omitted warmup", ["warmup"], 0),
            ("Forward sample removed", ["forward_ns"], lambda q: q[1:]),
            ("Nonfinite optimizer", ["step_values", 0], math.inf),
            ("Optimizer memory overrun", ["step_peak_bytes"], c["active_bytes"] + 1),
        ],
    )
    cap = dense()[1]
    exercise(
        lambda q: verify_matrix(q, cap),
        ref["capacity"]["corrected"],
        [
            ("Incorrect mass", ["mass", 0], 0.9),
            ("Corrupt cap", ["matrix", 1, 0], 0.9),
            ("Nonfinite transport", ["matrix", 1, 0], float("nan")),
        ],
    )
    exercise(
        hinge_values,
        ref["hinge"][0],
        [
            ("Hinge selection", ["index"], 3),
            ("Rigid displacement", ["points", 1, 0, 1], lambda v: v + 1.0),
        ],
    )
    exercise(
        scrambling,
        ref["invariance"],
        [
            ("Target influence", ["A", 0, "changed_bits"], 1),
            ("Forward signature", ["R1", 0, "sha256", 1, 1], "0" * 64),
        ],
    )
    check = read(phase / "fitted_metal.json")["records"]["val64"]
    w = archive(phase / "fitted.npz")
    z = archive(phase / "fitted_metal_val64.npz")
    exercise(
        lambda q: tensor_certificate(q, w, 64, check),
        z,
        [
            ("Nonfinite output", ["X", 0, 0], math.nan),
            ("Zero gradient", ["g_node"], lambda t: t * 0),
            ("Loss corruption", ["loss"], lambda t: t + 0.1),
            ("Wrong probability", ["P", 0, 1], 2.0),
        ],
    )
    require(len(tests) == len(set(tests)) and len(tests) >= 25)
    return tests
