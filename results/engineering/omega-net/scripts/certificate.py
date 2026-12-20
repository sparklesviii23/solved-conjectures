"""Independent finite checks on observations, targets and archived FP32 arrays."""

import argparse
import hashlib
import json
import math
from itertools import combinations
from pathlib import Path

import numpy as np
from collect import PLAN, ROOT, read, require, write
from lock import digest, verify

from omega.config import Config
from omega.data import prepare
from omega.runtime import load


def cross_split(task):
    sources = {"R1": "pdb_rna_splits", "R2": "mol3d_splits"}
    data = read(PLAN / (sources[task] + ".json"))
    fields = {"R1": ["id", "seq"], "R2": ["id", "scaffold", "smiles"]}[task]
    result = {}
    if task == "R1":
        from Bio.Align import PairwiseAligner

        align = PairwiseAligner(
            mode="global", match_score=2, mismatch_score=-1, open_gap_score=-8, extend_gap_score=-1
        )
    for left, right in combinations(("train", "val", "test"), 2):
        record = {}
        for key in fields:
            lset = {a[key] for a in data[left]}
            rset = {b[key] for b in data[right]}
            require(lset.isdisjoint(rset), task + " disjoint " + key)
            record[key + "_overlap"] = len(lset & rset)
        if task == "R1":
            size = 0
            maximum = -1
            witness = None
            for a in data[left]:
                for b in data[right]:
                    # The archived alignment uses descending source order for each pair.
                    first, last = sorted((a, b), key=lambda x: x["id"], reverse=True)
                    path = align.align(first["seq"], last["seq"])[0]
                    matches = int(path.counts().identities)
                    value = matches / path.length
                    if value > maximum:
                        maximum = value
                        witness = [a["id"], b["id"], matches, int(path.length)]
                    size += 1
            record.update(maximum=maximum, alignments=size, witness=witness)
            require(maximum <= 0.4, "identity ceiling")
        result[left + "_" + right] = record
    if task == "R1":
        maximum = max(v["maximum"] for v in result.values())
        require(maximum == read(PLAN / "public.json")["identity_max"], "R1 identity replay")
    return data, result


class Observations(dict):
    """Reject access outside the three admissible fields during preparation."""

    def __getitem__(self, key):
        require(key in ("M", "chords", "feats"), "input access " + str(key))
        return super().__getitem__(key)

    def get(self, key, default=None):
        require(key in ("M", "chords", "feats"), "input access " + str(key))
        return super().get(key, default)


def measure(task):
    records = load(task)
    approved = read(PLAN / ("public.json" if task.startswith("R") else "design.json"))
    cfg = Config()
    observations = 0
    res = dict(sha256=approved[task], splits={})
    if task.startswith("R"):
        frozen, res["disjoint"] = cross_split(task)
    floors = []
    ranks = set()
    counts = []
    for split, pool in records.items():
        n_edges = 0
        n_multivalent = 0
        degrees = []
        order = []
        dense = 0
        unknown = []
        if task.startswith("R"):
            require([v["id"] for v in pool] == [v["id"] for v in frozen[split]], task + " id order")
        for idx, r in enumerate(pool):
            n = int(r["N"])
            order.append(n)
            inputs = Observations({key: r[key] for key in ("M", "chords", "feats")})
            b = prepare(inputs, task, cfg)
            observations += 1
            layout = b["layout"]
            require(
                layout.dense == (n <= cfg.threshold) and layout.slots <= n, task + " slot bound"
            )
            dense += int(layout.dense)
            if task == "R2":
                bonds = {tuple(sorted(map(int, p))) for p in r["chords"]}
                adj = b["bonds"]
                emitted = {(i, int(j)) for i, row in enumerate(adj) for j in row if j >= 0}
                require(emitted == bonds | {(j, i) for i, j in bonds}, "edge preservation")
                n_edges += len(bonds)
                count = np.count_nonzero(adj >= 0, axis=1)
                n_multivalent += int(np.sum(count >= 3))
                degrees.append(int(max(count)))
            if task == "R1" and split == "test":
                x = np.asarray(r["X"], dtype=float)
                i, j = np.triu_indices(n, 12)
                squared = ((x[i] - x[j]) ** 2).sum(axis=1)
                counts.append(dict(order=n, eligible=len(i), positives=int((squared < 8**2).sum())))
            if task == "D" and split == "test":
                x = np.asarray(r["X"], dtype=float)
                squared = ((x[:, None] - x) ** 2).sum(axis=2)
                singular = np.linalg.svd(squared, compute_uv=False)
                ranks.add(int((singular > 1e-9 * singular[0]).sum()))
                floors.append(float(np.linalg.norm(singular[5:]) / np.linalg.norm(singular)))
            if task == "A" and split == "test":
                # Preserve the count only. This field is never supplied to prepare().
                unknown.append(len(r["contacts"]))
        summary = dict(count=len(pool), orders=[min(order), max(order)], dense=dense)
        if task == "R2":
            summary.update(
                edges=n_edges, degree_at_least_three=n_multivalent, max_degree=max(degrees)
            )
        if unknown:
            summary.update(reference_contacts=sum(unknown))
        res["splits"][split] = summary
    res["inputs_checked"] = observations
    if task == "R1":
        res["contacts"] = dict(
            rows=counts,
            positives=sum(i["positives"] for i in counts),
            eligible=sum(i["eligible"] for i in counts),
            cases_with_positives=sum(i["positives"] > 0 for i in counts),
        )
    if task == "D":
        expected = approved["thresholds"]["floors"]
        require(ranks == {expected["rank_sq"]}, "squared-distance rank")
        mean = math.fsum(floors) / len(floors)
        require(abs(mean - expected["rigorous_sq_floor"]) < 1e-12, "rank floor")
        res["rank"] = ranks.pop()
        res["floor"] = mean
        res["per_case"] = floors
    return res


def arrays():
    path = ROOT / "locked-m4"
    refs = read(path / "manifest.json")["references"]
    records = {}
    for file, h in sorted(refs.items()):
        source = Path("references") / file
        require(digest(source) == h, file + " reference checksum")
        info = read(path / ("challenge.json" if file.startswith("challenge") else "parity.json"))[
            "payload"
        ]
        config = info["config"].copy()
        config.pop("reference_qr")
        key = hashlib.sha256(
            json.dumps(config, sort_keys=True).encode() + info["weights_sha256"].encode()
        ).hexdigest()
        with np.load(source, allow_pickle=False) as d:
            require(str(d["key"]) == key, file + " parameters")
            x = d["X"].astype(float)
            n = len(x)
            require(x.shape == (n, 3), "reconstruction dimension")
            require(info["rows"][str(n)]["loss"] == float(d["loss"]), file + " loss")
            for name in d.files:
                if name != "key":
                    require(np.isfinite(d[name]).all(), file + " finite " + name)
            adj = d["edge_index"]
            mask = d["edge_mask"]
            require(
                adj.shape == mask.shape and ((mask == 1) | (mask == 0)).all(), "edge dimensions"
            )
            require(np.all((adj >= 0) & (adj < n)), "edge range")
            for indices, on in zip(adj, mask, strict=True):
                selected = indices[on != 0]
                require(len(np.unique(selected)) == len(selected), "duplicate edge")
            squared = ((x[:, None] - x) ** 2).sum(-1)
            dist_error = float(
                np.max(np.abs(d["distances"].astype(float) - np.sqrt(squared + 1e-8)))
            )
            relative = dist_error / float(np.max(d["distances"]))
            require(relative <= np.finfo("float32").eps * 3, "distance diagnostic")
            sig = np.linalg.svd(squared, compute_uv=False)
            rank = int((sig > sig[0] * 1e-10).sum())
            require(rank <= 5, "output rank certificate")
            count = sum(d[k].size for k in d.files if k.startswith("g_"))
            require(count == info["params"], "derivative parameter count")
            records[file] = dict(
                parameters=count,
                sha256=h,
                order=n,
                rank=rank,
                sigma_ratio=float(sig[5] / sig[0]),
                distance_relative=relative,
            )
    return records


def extract_examples(check):
    pool = load("A")["val"]
    record = {}
    for prefix, index in (("val", 0), ("challenge", 1)):
        for n in read(PLAN / "acceptance.json")["parity"]["order"]:
            row = [v for v in pool if v["N"] == n][index]
            for k in ("feats", "M", "chords", "X"):
                a = np.asarray(row[k])
                require(a.dtype.kind in "iuf" and np.isfinite(a).all(), "portable numeric input")
                record[f"{prefix}{n}_{k}"] = a
    path = Path("references/observations.npz")
    if not check and not path.exists():
        np.savez_compressed(path, **record)
    with np.load(path, allow_pickle=False) as arrays:
        require(set(arrays.files) == set(record), "example fields")
        for k, r in record.items():
            a = arrays[k]
            require(
                a.shape == r.shape and a.dtype == r.dtype and a.tobytes() == r.tobytes(),
                "example data " + k,
            )
    return dict(name=path.name, sha256=digest(path), source=read(PLAN / "design.json")["A"])


def certificate(check):
    return dict(
        lock=verify(),
        tasks={task: measure(task) for task in ("A", "D", "R1", "R2")},
        references=arrays(),
        observations=extract_examples(check),
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    file = ROOT / "certificate.json"
    d = certificate(args.check)
    if args.check:
        require(d == read(file), "certificate replay")
    else:
        write(file, d)
    print(
        "Validated",
        sum(v["inputs_checked"] for v in d["tasks"].values()),
        "input records and",
        len(d["references"]),
        "reference arrays",
    )


if __name__ == "__main__":
    main()
