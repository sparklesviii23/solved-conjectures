# (c) 2026 Vlad-Andrei Pomirleanu
"""Phase 1 certificates with numerical reconstruction of every recorded tensor error."""

from itertools import combinations
from functools import lru_cache
import hashlib, math, re, zipfile
from pathlib import Path
import numpy as np
from compare import ENGINES, MODES, CASES, signature
from capcheck import dense, interval
from inputs import AUTHOR, SETS, read, dataset
from sigma.model import initialize
from omega.scoring import dmat
from omega.parity import compare
from seal import sha, sources
from plans import CALIBRATION
from diagnose import aggregate, inspect
from hingecheck import GOOD, BAD, hinged
from inputs import signature as input_signature


def require(value, message="Numerical certificate"):
    if not value:
        raise ValueError(message)


def verify_matrix(record, ref):
    z = np.asarray(record["matrix"])
    mass = np.asarray(record["mass"])
    require(z.shape == ref.shape and mass.shape == (len(z),))
    require(np.isfinite(z).all() and np.isfinite(mass).all() and np.isfinite(ref).all())
    error = float(abs(z - ref).max())
    require(error < 1.0e-6 and np.max(abs(mass - z.sum(1))) < 1.0e-6)
    return error, max(float(mass.max()), float(z.sum(1).max()))


def hinge_values(r):
    y = np.asarray(r["points"])
    case = r["case"]
    _, x, *_ = hinged(case)
    require(
        np.array_equal(x, r["initial_points"])
        and y.shape == (4, len(x), 3)
        and np.isfinite(y).all()
    )
    d = dmat(x)
    mask = np.kron(np.eye(2), np.ones((14, 14))).astype(bool)
    distortion = max(float(abs(dmat(q) - d)[mask].max()) for q in y)
    en = np.asarray(r["energy"])
    index = int(np.argmin(en))
    require(
        en.shape == (4,) and np.isfinite(en).all() and index == r["index"] and r["selected"] is True
    )
    require(index == (0 if case == "impossible" else 1))
    require(r["source"] == {"joint": [1, 2], "impossible": [0, 1], "single": [1, 0]}[case])
    require(abs(distortion - r["distortion"]) < 2.0e-8 and distortion < 0.15)
    final = float(dmat(y[index])[GOOD])
    require(
        abs(final - r["final"]) < 1.0e-5 and abs(d[GOOD] - r["initial"]) < 1.0e-9 and d[GOOD] > 16.0
    )
    require(abs(d[BAD] - r["impossible"]) < 1.0e-8)
    require(
        all(
            abs(dmat(z)[BAD] - v) < 1.0e-5 and v > 16
            for z, v in zip(y, r["false_range"], strict=True)
        )
    )
    if case == "impossible":
        require(min(en[1:]) > en[0] and final > 16.0)
    else:
        require(final < 7.0 and en[0] > en[1])
    if case == "joint":
        require(min(en[2:]) > en[1])
    return dict(
        case=case,
        initial=r["initial"],
        final=r["final"],
        energy=r["energy"],
        index=index,
        distortion=r["distortion"],
    )


@lru_cache(maxsize=1)
def pattern_digest():
    h = hashlib.sha256()
    for k in range(23):
        for start in range(1 << k, 1 << (k + 1), 1 << 17):
            m = np.arange(start, min(start + (1 << 17), 1 << (k + 1)), dtype="<u4")
            h.update(m.tobytes())
            h.update((m | np.uint32(0x80000000)).tobytes())
    return h.hexdigest()


def scrambling(log):
    require(set(log) == set(SETS))
    for task, rows in log.items():
        data = dataset(task)
        if task in ("A", "D"):
            expected = [
                next(e for e in data["val"] if len(e["X"]) == n)
                for n in sorted(set(len(e["X"]) for e in data["val"]))
            ]
        else:
            expected = [data["train"][0], data["val"][0]]
        for r, e in zip(rows, expected, strict=True):
            require(r["source"] == input_signature(e, task) and r["n"] == len(e["feats"]))
            require(len(r["sha256"]) == (4 if task in ("R1", "Scratch") else 3))
            require(
                len(set(map(tuple, r["sha256"]))) == 1
                and r["changed_bits"] == 0
                and min(r["bytes"]) > 0
            )
            require(all(re.fullmatch(r"[a-f0-9]{64}", s) for s in r["sha256"][0]))


def archive(p):
    with zipfile.ZipFile(p) as z:
        require(z.comment == AUTHOR.encode())
    with np.load(p, allow_pickle=False) as data:
        require(len(data.files) == len(set(data.files)))
        return dict(data)


def backend(name, device):
    require(device["precision"] == "FP32" and device["host_threads"] == 2)
    require(device["backend"] == ("torch" if name == "cpu" else "mlx"))
    require(device["device"] == ("Apple M4 Pro" if name == "metal" else "CPU"))


def evidence(path, engine):
    d = read(path / f"evidence_{engine}.json")
    backend(engine, d["info"])
    require(
        d["author"] == AUTHOR
        and d["rss_peak"] < 10500000000
        and d["guard"]
        and d["network_disabled"]
        and d["blocked"] == 0
    )
    require(d["interval"] == interval())
    require(
        d["subnormals"]
        == dict(count=16777214, bit_errors=0, sha256=pattern_digest(), band_count=23)
    )
    scrambling(d["invariance"])
    h = [hinge_values(z) for z in d["hinge"]]
    require([v["case"] for v in h] == ["joint", "impossible", "single"])
    raw, cap = dense()
    e, r = verify_matrix(d["capacity"]["literal"], raw)
    f, c = verify_matrix(d["capacity"]["corrected"], cap)
    require(r > 0.5198 and c <= 0.5)
    counts = {}
    for suite in ("base", "sigma"):
        log = (path / f"{suite}_{engine}.log").read_text()
        matches = re.findall(r"(\d+) passed in ", log)
        require(
            len(matches) == 1
            and not re.search(r"failed|skipped|xfailed|error|warning", log.lower())
        )
        counts[suite] = int(matches[0])
    require(counts["base"] == 85 and counts["sigma"] >= 79)
    return dict(
        tests=counts,
        hinge=h,
        raw_max=r,
        cap_max=c,
        raw_error=e,
        cap_error=f,
        subnormals=d["subnormals"],
        scramble_cases=sum(map(len, d["invariance"].values())),
        changed_bits=0,
        info=d["info"],
    )


def tensor_certificate(x, w, n, record):
    require(
        set(x)
        == {
            "X",
            "edge_index",
            "mask",
            "loss",
            "chi",
            "distances",
            "d0",
            "d1",
            "P",
            "confidence",
            "elastic",
        }
        | {"g_" + k for k in w}
    )
    require(x["X"].shape == (n, 3) and x["loss"].shape == ())
    require(x["distances"].shape == (n, n) and x["chi"].shape == (n,))
    require(all(x[k].shape == (n, n) for k in ("d0", "P", "d1", "confidence", "elastic")))
    require(np.max(abs(dmat(x["X"]) - x["distances"]) * (1.0 - np.eye(n))) < 1.0e-4)
    require(
        np.min(x["P"]) > 0
        and np.max(x["P"]) < 1
        and np.min(x["d1"]) > 3.8
        and np.max(x["d1"]) < 7.8
    )
    require(all(np.isfinite(v).all() for v in x.values()))
    require(all(x["g_" + k].shape == v.shape and np.any(x["g_" + k]) for k, v in w.items()))
    require(record["weights"] == signature(w) and record["signatures"] == [signature(x)] * 3)


def compare_all(folder, mode, fitted):
    audits = {}
    docs = {engine: read(folder / f"{mode}_{engine}.json") for engine in ENGINES}
    for engine, d in docs.items():
        backend(engine, d["info"])
        require(set(d["records"]) == set(CASES) and d["author"] == AUTHOR)
    for label in CASES:
        ref = initialize(int(label.startswith("challenge"))) if mode == "initial" else fitted
        n = int(re.search(r"[0-9]+", label)[0])
        entries = {}
        for engine, document in docs.items():
            arrays = archive(folder / f"{mode}_{engine}_{label}.npz")
            tensor_certificate(arrays, ref, n, document["records"][label])
            entries[engine] = arrays
        for a, b in combinations(ENGINES, 2):
            out, grads = {}, {}
            for h, j in ((a, b), (b, a)):
                trial = compare(entries[h], entries[j])
                require(
                    trial["pass_strict"] and set(trial["gradients"]) == set(ref),
                    label + " " + a + " " + b,
                )
                for key, val in trial["outputs"].items():
                    out[key] = max(out.get(key, 0.0), val)
                for key, val in trial["gradients"].items():
                    grads[key] = max(grads.get(key, 0.0), val)
            audits[label + "_" + a + "_" + b] = dict(
                case=label,
                engines=[a, b],
                outputs=out,
                gradients=grads,
                max_output=max(out.values()),
                max_gradient=max(grads.values()),
            )
    return audits


def enrichment():
    recorded = read("results/enrichment.json")
    ref = inspect(False)
    for key, rows in recorded["rows"].items():
        clean = [
            {k: v for k, v in row.items() if k not in ("samples_ns", "thread_ns")} for row in rows
        ]
        require(clean == ref["rows"][key], "Face counts")
    result = aggregate(recorded)
    require(set(result) == {"train", "val"})
    for val in result.values():
        require(val["maximum_ms"] < 3.0 and val["core"]["ratio"] > 1.0)
    return result


def elapsed_history():
    record = read("results/development/elapsed_only.json")
    clean = read("results/enrichment.json")
    rows = []
    for key, entries in record["rows"].items():
        for old, new in zip(entries, clean["rows"][key], strict=True):
            require(all(old[k] == new[k] for k in old if k != "samples_ns"))
            rows.extend(old["samples_ns"])
    return dict(
        calls=len(rows), above=sum(t >= 3000000 for t in rows), maximum_ms=max(rows) * 1.0e-6
    )


def phasecheck(folder=Path("results/phase")):
    meta = read(folder / "run.json")
    require(
        meta["author"] == AUTHOR and meta["charge_usd"] == 0 and meta["source"] == sha(sources())
    )
    expected = (
        [k + "_" + s for s in ENGINES for k in ("base", "sigma", "record")]
        + ["fit"]
        + ["compare_" + e for e in ENGINES]
    )
    last = 0
    for key, row in zip(expected, meta["runs"], strict=True):
        require(row["key"] == key and last <= row["start_ns"] < row["end_ns"])
        last = row["end_ns"]
    local = {engine: evidence(folder, engine) for engine in ENGINES}
    require(len({v["tests"]["sigma"] for v in local.values()}) == 1)
    fit = read(folder / "fit.json")
    fitted = archive(folder / "fitted.npz")
    initial = initialize(0)
    require(
        fit["author"] == AUTHOR
        and fit["weights"] == signature(fitted)
        and fit["initial"] == signature(initial)
    )
    require(
        fit["prior"] == read(CALIBRATION)["by_task"]["A"]["logit"] and set(fitted) == set(initial)
    )
    require(
        all(
            fitted[k].shape == v.shape
            and np.isfinite(fitted[k]).all()
            and not np.array_equal(fitted[k], v)
            for k, v in initial.items()
        )
    )
    indices = np.random.default_rng(413).permutation(len(dataset("A")["train"]))[:128]
    require(
        [i for i, z in fit["steps"]] == indices.tolist()
        and all(math.isfinite(z) and z > 0 for i, z in fit["steps"])
    )
    all_pairs = {mode: compare_all(folder, mode, fitted) for mode in MODES}
    checks = [q for d in all_pairs.values() for q in d.values()]
    summary = dict(
        comparisons=len(checks),
        max_output=max(q["max_output"] for q in checks),
        max_gradient=max(q["max_gradient"] for q in checks),
        mismatches=0,
        repeats=3,
        tensors=len(fitted),
        updates=len(indices),
    )
    require(
        summary["comparisons"] == 36
        and max(summary["max_output"], summary["max_gradient"]) < 1.0e-5
    )
    return dict(
        author=AUTHOR,
        source=meta["source"],
        local=local,
        parity=all_pairs,
        summary=summary,
        capacity_interval=interval(),
        enrichment=enrichment(),
        timing_history=elapsed_history(),
    )
