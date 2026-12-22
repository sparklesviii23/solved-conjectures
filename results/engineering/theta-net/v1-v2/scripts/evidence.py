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
from theta.model import initialize
from omega.scoring import dmat
from omega.parity import compare
from seal import sha, sources
from register import CALIBRATION
from grouping import grouped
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
        ordered = sorted(data["val"], key=lambda r: len(r["X"]))
        expected = [data["train"][0], ordered[0], ordered[-1]]
        if task == "A":
            from scaledata import make

            expected = [ordered[0], ordered[-1], make(600)]
        if task in ("R1","Scratch"):
            from words import planted
            expected.extend(planted(n) for n in ((301,600) if task=="R1" else (512,)))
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
    patch = d["patch"]
    require(patch["disjoint"] == 2 and patch["plaques"] == 4 and patch["sheet"] > 0)
    require(min(patch["initial"]) > 16.0 and max(patch["distances"]) < 7.5)
    require(len(patch["distances"]) == 4 and np.isfinite(patch["distances"]).all())
    require(patch["sheet"] == int(np.argmin(patch["energies"])))
    expected = [
        (r["key"], r["n"])
        for t in ("R1", "Scratch")
        for a in ("train", "val")
        for r in grouped(t, a)
    ]
    timing = d["timings"]
    require([(r["key"], r["n"]) for r in timing] == expected)
    limits = {"partition": 3.0, "modes": 2.0}
    times = {}
    for k, bound in limits.items():
        values = np.asarray([r[k] for r in timing])
        require(values.shape == (len(expected), 9) and np.all(values > 0))
        v = values * 1.0e-6
        times[k] = dict(
            median_ms=float(np.median(v)),
            max_ms=float(np.max(v)),
            worst_median_ms=float(np.max(np.median(v, axis=1))),
            samples=int(v.size),
            over=int(np.sum(v >= bound)),
        )
        require(times[k]["worst_median_ms"] < bound, k + " latency")
    counts = {}
    for suite in ("base", "sigma", "theta","v2"):
        log = (path / f"{suite}_{engine}.log").read_text()
        matches = re.findall(r"(\d+) passed in ", log)
        require(
            len(matches) == 1
            and not re.search(r"failed|skipped|xfailed|error|warning", log.lower())
        )
        counts[suite] = int(matches[0])
    require(counts["base"] == 85 and counts["sigma"] == 79 and counts["theta"] >= 61)
    require(counts["v2"]>=35 and sum(counts.values())>=260)
    v2 = proof_check(d["witnesses"])
    require(d["witnesses"]["ribbon_stream"]["staged_reference"]==(engine=="mlx"))
    require(all(d["witnesses"][t]["reference_width"]==0 for t in ("stream","ribbon_stream")))
    return dict(
        tests=counts,
        v2=v2,
        patch=patch,
        timing=times,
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


def tensor_certificate(x, w, n, record, label):
    more = set()
    if label in ("R1", "Scratch"):
        more = {"polarity", "global_chi", "log_ratio", "order", "E", "sheets"}
    if label == "D":
        more = {"E", "sheets"}
    if label in ("ribbon600","duplex600"):
        more = {"clashes","global_chi","log_ratio","order","E","sheets"}
    if n > 512:
        more.add("columns")
    if "sheets" in more:
        require(x["sheets"].shape == (4, n, 3) and x["E"].shape == (4,))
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
        | more
    )
    require(x["X"].shape == (n, 3) and x["loss"].shape == ())
    require(x["distances"].shape == (n, n if n<=512 else 16) and x["chi"].shape == (n,))
    require(
        all(
            x[k].shape == (n, n if n <= 512 else 16)
            for k in ("d0", "P", "d1", "confidence", "elastic")
        )
    )
    if n<=512:
        require(np.max(abs(dmat(x["X"]) - x["distances"]) * (1.0 - np.eye(n))) < 1.0e-4)
    else:
        ids = x["columns"]
        require(ids.shape==(n,16) and ids.dtype==np.int32 and ids.min()>=0 and ids.max()<n)
        diff = x["X"][:,None]-x["X"][ids]
        d = np.sqrt((diff*diff).sum(-1)+1.e-6)
        require(np.max(np.abs(d-x["distances"])) < 1.e-4)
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
    from compare import cases

    sizes = {label: (len(e["feats"]),seed) for label, task, seed, e, p in cases()}
    for label in CASES:
        n,seed = sizes[label]
        ref = initialize(seed) if mode == "initial" else fitted
        entries = {}
        for engine, document in docs.items():
            arrays = archive(folder / f"{mode}_{engine}_{label}.npz")
            tensor_certificate(arrays, ref, n, document["records"][label], label)
            entries[engine] = arrays
        for a, b in combinations(ENGINES, 2):
            out, grads, directions = {}, {}, []
            for h, j in ((a, b), (b, a)):
                trial = compare(entries[h], entries[j])
                require(
                    trial["pass_strict"] and set(trial["gradients"]) == set(ref),
                    label + " " + a + " " + b,
                )
                directions.append(dict(reference=h,comparison=j,
                                       output=max(trial["outputs"].values()),
                                       gradient=max(trial["gradients"].values())))
                for key, val in trial["outputs"].items():
                    out[key] = max(out.get(key, 0.0), val)
                for key, val in trial["gradients"].items():
                    grads[key] = max(grads.get(key, 0.0), val)
            audits[label + "_" + a + "_" + b] = dict(
                case=label,
                engines=[a, b],
                directions=directions,
                outputs=out,
                gradients=grads,
                max_output=max(out.values()),
                max_gradient=max(grads.values()),
            )
    return audits


def phasecheck(folder=Path("results/phase")):
    meta = read(folder / "run.json")
    require(
        meta["author"] == AUTHOR and meta["charge_usd"] == 0 and meta["source"] == sha(sources())
    )
    expected = (
        [k + "_" + s for s in ENGINES for k in ("base", "sigma", "theta", "v2", "record")]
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
        fit["prior"]
        == {k: v["logit"] for k, v in read(CALIBRATION)["by_task"].items()}
        and set(fitted) == set(initial)
    )
    require(
        all(
            fitted[k].shape == v.shape
            and np.isfinite(fitted[k]).all()
            and not np.array_equal(fitted[k], v)
            for k, v in initial.items()
        )
    )
    from compare import TASKS

    rng = np.random.default_rng(413)
    counts = {t: len(dataset(t)["train"]) for t in TASKS}
    indices = [(t, int(rng.integers(counts[t]))) for t in TASKS * 32]
    require([(t, i) for t, i, v in fit["steps"]] == indices)
    require(all(math.isfinite(v) and v > 0 for t, i, v in fit["steps"]))
    all_pairs = {mode: compare_all(folder, mode, fitted) for mode in MODES}
    checks = [q for d in all_pairs.values() for q in d.values()]
    summary = dict(
        tests=sum(sum(v["tests"].values()) for v in local.values()),
        comparisons=len(checks),
        directional=2 * len(checks),
        max_output=max(q["max_output"] for q in checks),
        max_gradient=max(q["max_gradient"] for q in checks),
        mismatches=0,
        repeats=3,
        tensors=len(fitted),
        updates=len(indices),
    )
    require(
        summary["comparisons"] == len(CASES) * 6
        and summary["directional"] >= 168
        and summary["tests"] >= 780
        and max(summary["max_output"], summary["max_gradient"]) < 1.0e-5
    )
    from numerical_replay import inventory
    return dict(
        author=AUTHOR,
        source=meta["source"],
        reconstruction=inventory(folder),
        local=local,
        parity=all_pairs,
        summary=summary,
        capacity_interval=interval(),
        steps={k: sum(1 for t, i in indices if t == k) for k in TASKS},
    )

def proof_check(z):
    """Check all primal and reverse directions on the prescribed finite witnesses."""
    w = initialize(0)
    require(set(z)=={"stack","fused","stream","ribbon_stream","corridor","ribbon","hierarchy","matched","rank","unseen"})
    shear = z["stack"]
    require(shear["word_errors"]==shear["wrap_errors"]==0 and shear["layers"]==4)
    require([v["tile_rows"] for v in shear["comparisons"]]==[0,64,2048,4096])
    for part in shear["comparisons"]:
        require(part["changed_bits"]==0 and len(part["errors"])==18)
        require(0<=min(part["errors"])<=max(part["errors"])<1.e-6)
    fuse = z["fused"]
    require(fuse["terminal"]==fuse["reversed"]==fuse["forward"]==0 and len(fuse["errors"])==10)
    require(0<=min(fuse["errors"])<=max(fuse["errors"])<1.e-6)
    streams={}
    for name,n,seed in (("stream",4160,0),("ribbon_stream",4097,1)):
        stream = z[name]
        require(stream["order"]==n and stream["seed"]==seed)
        require(type(stream["staged_reference"]) is bool)
        require(name=="ribbon_stream" or not stream["staged_reference"])
        require(stream["terms"]==sum(a.size for a in w.values()))
        require([q["tile_rows"] for q in stream["rows"]]==[64,2048,4096])
        fields={"X","loss","chi","d0","d1","P","elastic","confidence"}
        if name=="ribbon_stream":
            fields |= {"E","order","sheets","clashes","global_chi","log_ratio"}
        for q in stream["rows"]:
            require(set(q["bits"])==fields)
            require(all(type(v) is int and v==0 for v in q["bits"].values()))
            require(set(q["relative"])==set(w))
            require(all(0<=e<1.e-6 for e in q["relative"].values()))
        streams[name]=max(max(q["relative"].values()) for q in stream["rows"])
    c = z["corridor"]
    require(c["order"]==10000 and c["rungs"]==18 and c["span"]>9900 and c["genus"]==0)
    require(len(c["milliseconds"])==4 and min(c["milliseconds"])>0)
    require(c["median"]==np.median(c["milliseconds"][1:])<25.)
    r = z["ribbon"]
    require(r["order"]==32768 and r["slots"]==16 and len(r["seam"])==4)
    require(r["shapes"]["output.sheets"]==[4,32768,3])
    from allocation_audit import required,MODULES
    trace = r["trace"]
    require(trace["order"]==32768 and trace["witness"]==required(32768))
    require(set(trace["largest"])==set(trace["observed"])<=MODULES)
    require({"theta.sparse_origami","theta.fast_prep","theta.multigrid","theta.streaming"}<=set(trace["observed"]))
    require(min(trace["observed"].values())>0 and trace["observed"]["theta.sparse_origami"]>=16)
    require(all(sum(u>=32768 for u in shape)<2 for shape in trace["largest"].values()))
    require(all(sum(u>=32768 for u in shape)<2 for shape in r["shapes"].values()))
    require(np.isfinite(r["seam"]).all() and len(r["clashes"])==4 and 0<=r["sheet"]<4)
    require([item["seed"] for item in z["hierarchy"]]==[13,29,79])
    from product_bound import validate as certified_product
    from pivot_sensitivity import equal_support
    require([item["seed"] for item in z["matched"]]==[103,107,109,113,127])
    for h in z["matched"]:
        facts=h["selection"]
        require(facts==equal_support(h["seed"])[0],"Feature pivots")
        require(facts["global_boundary"]==8 and facts["local_boundary"]==0)
        require(facts["flat"]==dict(width=28,residual=12*48*32))
        require(facts["two_level"]==dict(width=28,residual=4*48*32))
    for h in z["hierarchy"]+z["matched"]:
        require(certified_product(h["enclosure"]), "Product enclosure")
        require(h["order"]==2048 and h["ratio"]==h["flat"]/h["two_level"]>=2.5)
        require(h["contracted"]<1.e-5 and h["interpolation"]<1.e-5)
        require(len(h["scaled_inner_products"])==6 and max(h["scaled_inner_products"])<1.e-5)
    rank = z["rank"]
    require(rank["order"]==32768 and len(rank["leaf_ranks"])==8)
    require(rank["minimum"]==min(rank["leaf_ranks"])-8>2000)
    product = rank["product"]
    require(product["block_count"]==512 and product["rank_cost"]==16 and product["modulus"]==65521)
    require(len(product["nonzero"])==len(product["restricted_counts"])==len(product["cutoffs"])==4)
    require(all(t>0. for t in product["cutoffs"]) and max(product["nonzero"])<=512)
    require(product["exact_lower"]==4*min(product["nonzero"])-16>2000)
    require(product["numerical_lower"]==min(product["restricted_counts"])-16>2000)
    require(max(product["restricted_counts"])<=2048)
    require(len(rank["additional"])==2)
    for k,graph in enumerate([rank["graph"],*rank["additional"]]):
        require(graph["order"]==32768 and graph["stage"]==0 and graph["seed"]==k)
        anchor = graph["anchor"]
        require(anchor["modulus"]==65521 and anchor["rank_cost"]==16 and anchor["block_count"]==512)
        require(len(anchor["nonzero"])==len(anchor["cutoffs"])==len(anchor["restricted_counts"])==4)
        require(min(anchor["cutoffs"])>0 and np.isfinite(anchor["cutoffs"]).all())
        require(0<=min(anchor["restricted_counts"])<=max(anchor["restricted_counts"])<=2048)
        require(max(anchor["nonzero"])<=512)
        require(anchor["exact_lower"]==4*min(anchor["nonzero"])-16>2000)
        require(anchor["numerical_lower"]==min(anchor["restricted_counts"])-16)
        interior = graph["interior"]
        require(interior["order"]==32768 and interior["rank_cost"]==16 and interior["cap"]==16)
        require(16<=interior["minimum_sites"]<=64 and interior["kept"]==8192)
        require(len(interior["counts"])==len(interior["cutoffs"])==len(interior["local_counts"])==4)
        require(max(interior["counts"])<=interior["kept"] and min(interior["cutoffs"])>0)
        require(np.isfinite(interior["cutoffs"]).all())
        require(interior["lower"]==min(interior["counts"])-16>2000)
        require(min(interior["local_counts"])>2000 and max(interior["local_counts"])<=2048)
    require(z["unseen"]["same_samples"] and z["unseen"]["product_gap"]>0)
    return dict(word_errors=0,stream_bits=0,
                stream_gradient=max(streams.values()),stream_controls=streams,
                reverse_gradient=max([max(fuse["errors"])]+[max(q["errors"]) for q in shear["comparisons"]]),
                corridor=c,ribbon=dict(seam=r["seam"],clashes=r["clashes"],trace=trace),
                hierarchy=z["hierarchy"],matched=z["matched"],rank=rank)

