# (c) 2026 Vlad-Andrei Pomirleanu
"""Fault injection against the same validators used by the release replay."""

from copy import deepcopy
from pathlib import Path
import math
from inputs import dataset, read
from register import PREFIX, CRITERIA, THETA
from evidence import proof_check
from capcheck import dense
from evidence import require, verify_matrix, hinge_values, scrambling, tensor_certificate, archive
from records import receipt, check_intervals, check_trace, check_weights, verify_row, verify_table, scale_row


def audit(root, where=PREFIX, phase=Path("results/phase")):
    tests = []
    c = read(CRITERIA)
    key = f"R1_{THETA}_0"
    r = read(where / key / "result.json")
    dev = where != PREFIX
    scale = "scale_256" if dev else "scale_32768"
    s = read(where / scale / "result.json")
    if dev:
        require(r["split"] == "val" and s["lock"] is None and r["lock"] is None)
        c["budgets"]["R1"] = r["budget_ns"] // 10**9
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
            ("Wrong model family", ["method"], "Sigma-Net"),
            ("Zero duration", ["receipt", "start_ns"], r["receipt"]["end_ns"]),
            ("Zero combined bytes", ["receipt", "combined_peak"], 0),
            ("Incorrect owner", ["author"], ""),
            ("Inventory substitution", ["lock"], "f" * 64),
            ("Different local device", ["info", "device"], "CPU"),
            ("Reduced precision", ["info", "precision"], "FP16"),
            ("Corrupted scalar count", ["params"], lambda n: n + 1),
            ("Schedule substitution", ["receipt", "job"], "scale_256"),
            ("Altered host", ["receipt", "host"], "remote"),
            ("Altered monitor", ["receipt", "combined_peak"], c["active_bytes"] + 1),
            ("Backend substitution", ["info", "backend"], "unknown"),
            ("Increased thread count", ["info", "host_threads"], 42),
            ("Zero resident bytes", ["receipt", "rss_peak"], 0),
            ("Zero time", ["receipt", "start_ns"], 0),
            ("Invalid charge", ["receipt", "charge_usd"], 1),
            ("Missing local guard", ["receipt", "deny_network"], False),
            ("Unexpected network event", ["receipt", "blocked_events"], 1),
            ("Process attribution", ["receipt", "pid"], -1),
            ("Reversed interval", ["receipt", "end_ns"], 1),
            ("Resident overrun", ["receipt", "rss_peak"], c["active_bytes"] + 1),
            ("Dropped allocation reserve", ["receipt", "stop_bytes"], c["active_bytes"]),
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
            ("Swapped task", ["task"], "Scratch"),
            ("Swapped method", ["method"], "Dense"),
            ("Zero preparation", ["prep_ns"], 0),
            ("Wrong selection metric", ["criterion"], "dist"),
            ("Update count", ["updates"], lambda n: n + 1),
            ("Sample substitution", ["steps", 0, 0], lambda x: (x + 1) % len(data["train"])),
            ("Negative duration", ["steps", 0, 1], -1),
            ("Validation timing", ["trace", 0, "train_ns"], 1),
            ("Validation sample omitted", ["trace", 0, "values"], lambda v: v[1:]),
            ("Negative RMSD", ["trace", 0, "validation_rmsd"], -1.0),
            ("Nonfinite validation", ["trace", 0, "values", 0], float("nan")),
            ("Wrong trace update", ["trace", 0, "step"], -1),
            ("Zero training peak", ["peak_bytes"], 0),
            ("Wrong per-step time", ["step_mean_ms"], -1.0),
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
    if c["config"]["window_period"]:
        parent=next(k for k,v in r["intervals"]["plan"].items() if v)
        exercise(lambda q:check_intervals(q,c,data),r,[
            ("Missing training interval",["intervals","plan",parent],lambda v:v[1:]),
            ("Changed interval origin",["intervals","plan",parent,0,0],lambda k:k+1),
            ("Changed interval length",["intervals","plan",parent,0,1],lambda n:n-1),
            ("Whole word multiplicity",["intervals","counts","0"],lambda v:v+1),
            ("Incorrect training subset",["intervals","counts","48"],lambda v:v+1)])
    view = r["validation_ablations"]["full"]
    exercise(
        lambda q: verify_row(q, data["val"][0], "R1", THETA, "full"),
        view["rows"][0],
        [
            ("Order mismatch", ["n"], 0),
            ("Different source", ["source"], ""),
            ("Zero latency", ["ns"], 0),
            ("Coordinate displacement", ["coordinates", 0, 0], lambda x: x + 10.0),
            ("Nonfinite coordinate", ["coordinates", 1, 1], float("inf")),
            ("Altered alignment", ["scores", "rmsd"], lambda x: x + 0.01),
            ("Wrong pair error", ["scores", "mae"], -1),
            ("Wrong bond error", ["scores", "bond"], -1),
            ("Wrong hit threshold", ["scores", "calls"], -1),
            ("Wrong expected hits", ["scores", "uniform_hits"], -1.0),
            ("False reflection", ["scores", "reflected"], lambda q: not q),
            ("Extra contact", ["scores", "hits"], lambda x: x + 1),
            ("Contact support", ["aux", "live"], lambda x: x + "00"),
            ("Support register", ["aux", "proposals"], lambda x: x + "00"),
            ("Wrong patch count", ["aux", "patches"], lambda x: x[:2]),
            ("Corrupt patch", ["aux", "patches", 0], lambda x: x + "00"),
            ("Nonfinite polarity", ["aux", "hand_score"], math.inf),
            ("Wrong energy minimum", ["aux", "sheet"], lambda q: (q + 1) % 4),
            ("Nonfinite energy", ["aux", "energy", 0], float("nan")),
        ],
    )
    exercise(
        lambda q: verify_table(q, data["val"], "R1", THETA),
        view,
        [
            ("Omitted example", ["rows"], lambda v: v[:-1]),
            ("Altered bond metric", ["mean", "bond"], lambda q: q + 0.1),
            ("Extra false positive", ["contacts", "fp"], lambda q: q + 1),
            ("False uniform count", ["contacts", "uniform_hits"], -1),
            ("Grouped denominator", ["grouped", "pairs"], -1),
            ("Changed funnel", ["funnel", "group", "live", "calls"], -1),
            ("Changed number of imposed edges", ["funnel", "entry", "imposed", "calls"], -1),
            ("Changed number of realized edges", ["funnel", "entry", "reached", "hits"], -1),
            ("Missing input group", ["groups"], lambda v: v[:-1]),
        ],
    )
    exercise(
        lambda q: scale_row(q, scale, c),
        s,
        [
            ("Scale identity", ["method"], "none"),
            ("Scale seed", ["seed"], -1),
            ("Scale mode", ["mode"], "unknown"),
            ("Repeat count", ["repeats"], 0),
            ("Cold step", ["step_warm_ns"], -1),
            ("Empty initialization", ["prep_ns"], []),
            ("Empty step", ["step_ns"], []),
            ("Negative scale duration", ["forward_ns", 0], -1),
            ("Zero device clock", ["receipt", "end_ns"], 0),
            ("Scale status", ["status"], "unknown"),
            ("Wrong graph order", ["n"], 16000),
            ("Truncated support", ["slots"], 1),
            ("Omitted warmup", ["warmup"], 0),
            ("Forward sample removed", ["forward_ns"], lambda q: q[1:]),
            ("Wrong step repetition", ["step_values"], []),
            ("Mismatched forward values", ["forward_values", 0], lambda q: q + 1.0),
            ("Zero forward allocation", ["forward_peak_bytes"], 0),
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
        lambda q: tensor_certificate(q, w, 64, check, "val64"),
        z,
        [
            ("Nonfinite output", ["X", 0, 0], math.nan),
            ("Zero gradient", ["g_node"], lambda t: t * 0),
            ("Loss corruption", ["loss"], lambda t: t + 0.1),
            ("Wrong probability", ["P", 0, 1], 2.0),
        ],
    )
    from records import check_prediction
    exercise(
        lambda q: check_prediction(q,where/scale),s,
        [
            ("Absent output fields",["output_digests"],{}),
            ("Invalid field digest",["output_digests","P"],"z"*64),
            ("Substituted scale coordinates",["output_digests","X"],"f"*64),
            ("Missing synchronized repeat",["matching_outputs"],lambda n:n-1),
            ("Invalid prediction archive",["prediction"],"e"*64),
            ("Invalid coordinate content",["coordinates"],"d"*64),
        ],
    )
    exercise(
        proof_check,ref["witnesses"],
        [
            ("Shear terminal bit",["fused","terminal"],1),
            ("Shear inverse bit",["fused","reversed"],1),
            ("Shear forward bit",["fused","forward"],1),
            ("Joint shear gradient",["fused","errors",0],1.e-6),
            ("Modular wrap",["stack","wrap_errors"],1),
            ("Retained word",["stack","word_errors"],1),
            ("Shear depth",["stack","layers"],3),
            ("Tiled shear",["stack","comparisons",1,"changed_bits"],1),
            ("Shear precision",["stack","comparisons",2,"errors",0],1.e-4),
            ("Stream order",["stream","order"],4096),
            ("Stream parameter count",["stream","terms"],0),
            ("Stream tile span",["stream","rows",0,"tile_rows"],32),
            ("Sparse ribbon final site",["ribbon_stream","order"],4096),
            ("Sparse ribbon activation",["ribbon_stream","rows",2,"bits","order"],1),
            ("Sparse ribbon coordinate",["ribbon_stream","rows",1,"bits","sheets"],1),
            ("Sparse ribbon derivative",["ribbon_stream","rows",0,"relative","node"],1.e-6),
            ("Stream loss differs",["stream","rows",1,"bits","loss"],1),
            ("Stream prediction differs",["stream","rows",2,"bits","X"],2),
            ("Stream gradient differs",["stream","rows",0,"relative","node"],1.e-6),
            ("Corridor order",["corridor","order"],1000),
            ("Short corridor",["corridor","span"],9900),
            ("Missing rung",["corridor","rungs"],17),
            ("Crossing corridor",["corridor","genus"],1),
            ("Corridor timing",["corridor","median"],26.),
            ("Missing timing",["corridor","milliseconds",2],0.),
            ("Dense sheet",["ribbon","shapes","output.sheets"],[4,32768,32768]),
            ("Dense metric",["ribbon","trace","witness","nystrom.block"],[32768,32768]),
            ("Dense phase",["ribbon","trace","witness","collapse.phase"],[4,32768,32768]),
            ("Missing stage trace",["ribbon","trace","observed","theta.sparse_origami"],0),
            ("Dense temporary",["ribbon","trace","largest","theta.sparse_origami"],[4,32768,32768]),
            ("Ineligible chart",["ribbon","sheet"],4),
            ("Too many slots",["ribbon","slots"],48),
            ("Undefined contact",["ribbon","seam",0],math.nan),
            ("Uncontrolled input radius",["hierarchy",1,"enclosure","inputs",1],0),
            ("Excess factor magnitude",["hierarchy",0,"enclosure","models","two_level","rows",0,"cross",1,1],1<<90),
            ("Missing integer factor",["hierarchy",1,"enclosure","models","flat","factor"],0),
            ("Inexact computed norm",["hierarchy",2,"enclosure","models","two_level","computed"],1),
            ("Inaccurate factor interval",["hierarchy",1,"enclosure","intervals","factor","flat",0],1),
            ("Insufficient real gain",["hierarchy",2,"enclosure","intervals","computed","lower_milli"],2499),
            ("Changed interface selection",["matched",2,"selection","pivots",0],-1),
            ("Changed leaf selection",["matched",2,"selection","leaves",1,1],-1),
            ("Unmatched pivot budget",["matched",0,"selection","flat","width"],20),
            ("Missing residual edge",["matched",1,"selection","two_level","residual"],6143),
            ("Inaccurate matched count",["matched",3,"enclosure","models","flat","computed"],0),
            ("Changed rank initialization",["rank","additional",0,"seed"],0),
            ("Collapsed extra graph",["rank","additional",1,"interior","local_counts",1],1052),
            ("Incorrect product ratio",["hierarchy",1,"ratio"],2.49),
            ("Nonorthogonal scales",["hierarchy",0,"scaled_inner_products",1],.01),
            ("Failed interpolation",["hierarchy",2,"interpolation"],.001),
            ("Sampled product mismatch",["hierarchy",0,"contracted"],.02),
            ("Insufficient rank",["rank","leaf_ranks",0],104),
            ("False rank bound",["rank","minimum"],2048),
            ("Missing rank blocks",["rank","product","block_count"],511),
            ("Inaccurate residue modulus",["rank","product","modulus"],2),
            ("Missing global rank cost",["rank","product","rank_cost"],8),
            ("False product rank",["rank","product","exact_lower"],2048),
            ("False spectral count",["rank","product","numerical_lower"],2048),
            ("Zero determinant count",["rank","product","nonzero",1],0),
            ("Unscaled threshold",["rank","product","cutoffs",0],-1.0),
            ("Unsupported rank count",["rank","product","restricted_counts",1],2049),
            ("Wrong graph order",["rank","graph","order"],16384),
            ("Wrong graph seed",["rank","graph","seed"],1),
            ("Wrong graph depth",["rank","graph","stage"],1),
            ("Invalid graph anchor count",["rank","graph","anchor","nonzero",1],0),
            ("Invalid graph anchor cutoff",["rank","graph","anchor","cutoffs",1],math.inf),
            ("Incorrect local rank",["rank","graph","interior","local_counts",1],2000),
            ("Unsupported interior rank",["rank","graph","interior","lower"],8192),
            ("Invalid compression size",["rank","graph","interior","kept"],16384),
            ("Missing interior row",["rank","graph","interior","minimum_sites"],15),
            ("Invalid interior cutoff",["rank","graph","interior","cutoffs",2],0.),
            ("Vanishing unseen product",["unseen","product_gap"],0.),
        ],
    )
    require(len(tests) == len(set(tests)) and len(tests) >= c["gates"]["negative_min"])
    return tests
