"""Account for repeated inputs without altering the official case-weighted score."""

import argparse
import hashlib
import math
import re
from collections import Counter

from collect import PLAN, ROOT, read, require, write
from lock import digest, verify

RECORD = ROOT / "r1_inputs.json"
SPLIT = PLAN / "pdb_rna_splits.json"


def rule():
    metric = read(PLAN / "design.json")["metrics"]["R1"]
    match = re.search(r"recall at ([\d.]+) A and separation >=(\d+)", metric)
    require(match, "contact definition")
    return float(match[1]), int(match[2])


def signature(observation):
    """Serialise array boundaries, types, shapes and every entry in C order."""
    parts = []
    for key in ("feats", "M", "chords"):
        a = observation[key]
        body = a.tobytes(order="C")
        description = (key + "|" + a.dtype.str + "|" + str(a.shape)).encode("ascii")
        parts.extend(
            (len(description).to_bytes(4, "big"), description, len(body).to_bytes(8, "big"), body)
        )
    return b"".join(parts)


def capture():
    import numpy as np

    from omega.runtime import load

    threshold, gap = rule()
    case_map = read(SPLIT)
    records = load("R1")
    splits = {}
    for name in ("train", "val", "test"):
        pool = records[name]
        require([v["id"] for v in pool] == [v["id"] for v in case_map[name]], "record order")
        grouped = {}
        for i, observation in enumerate(pool):
            # Equality of the complete byte strings determines membership.
            grouped.setdefault(signature(observation), []).append(i)
        groups = []
        for key, indices in grouped.items():
            n = len(pool[indices[0]]["feats"])
            row = dict(digest=hashlib.sha256(key).hexdigest(), members=indices, order=n)
            if name == "test":
                left, right = np.triu_indices(n, gap)
                codes = [0] * len(left)
                for bit, index in enumerate(indices):
                    xyz = np.asarray(pool[index]["X"], dtype=np.float64)
                    delta = xyz[left] - xyz[right]
                    positive = (delta * delta).sum(1) < threshold**2
                    for j in np.flatnonzero(positive):
                        codes[int(j)] |= 1 << bit
                row["patterns"] = [[k, v] for k, v in sorted(Counter(codes).items())]
            groups.append(row)
        splits[name] = groups
    return dict(
        implementation=verify(),
        archive=read(PLAN / "public.json")["R1"],
        split_sha256=digest(SPLIT),
        threshold=threshold,
        gap=gap,
        groups=splits,
    )


def bounds(patterns, n):
    """Sharp bounds for unrestricted binary calls shared by equal inputs."""
    require(isinstance(n, int) and n >= 1, "group size")
    require(
        patterns
        and all(
            type(bits) is int and 0 <= bits < 1 << n and type(count) is int and count > 0
            for bits, count in patterns
        ),
        "binary pattern histogram",
    )
    require(
        [b for b, c in patterns] == sorted(set(b for b, c in patterns)), "ordered unique patterns"
    )
    weights = [(bits.bit_count(), c) for bits, c in patterns]
    size = sum(c for w, c in weights)
    any_positive = sum(c for w, c in weights if w)
    common = sum(c for w, c in weights if w == n)
    return dict(
        eligible=size,
        positive=sum(w * c for w, c in weights),
        union=any_positive,
        common=common,
        conflict=any_positive - common,
        minimum_errors=sum(c * min(w, n - w) for w, c in weights),
        hits_at_zero_false_calls=n * common,
        calls_at_full_recall=n * any_positive,
    )


def uniform(groups, cases):
    expected = 0
    none = 1
    predicted = 0
    unique_calls = 0
    for g in groups:
        rows = [cases[i] for i in g["members"]]
        counts = {r["called"] for r in rows}
        require(len(counts) == 1, "equal call counts on repeated inputs")
        k = counts.pop()
        total, positives = g["eligible"], g["union"]
        require(type(k) is int and 0 <= k <= total, "valid call count")
        require(sum(r["pairs"] for r in rows) == g["positive"], "case targets")
        predicted += len(rows) * k
        unique_calls += k
        expected += k * g["positive"] / total
        none *= math.comb(total - positives, k) / math.comb(total, k)
    return dict(
        predicted=predicted,
        draws=unique_calls,
        expected=expected,
        none=none,
        observed=sum(r["hits"] for r in cases),
    )


def derive(record, certificate):
    threshold, gap = rule()
    require(
        record["implementation"] == verify()
        and record["archive"] == certificate["sha256"]
        and record["split_sha256"] == digest(SPLIT)
        and record["threshold"] == threshold
        and record["gap"] == gap,
        "R1 audit anchors",
    )
    official = read(SPLIT)
    split_counts = {}
    groups = []
    seen = set()
    for name in ("train", "val", "test"):
        rows = official[name]
        stats = certificate["splits"][name]
        observed = record["groups"][name]
        sequences = {}
        for i, row in enumerate(rows):
            sequences.setdefault(row["seq"], []).append(i)
        require(
            list(sequences.values()) == [g["members"] for g in observed],
            "input and sequence partitions",
        )
        require(
            len(rows) == stats["count"]
            and stats["orders"] == [min(map(len, sequences)), max(map(len, sequences))],
            "case and length totals",
        )
        split_counts[name] = dict(**stats, unique=len(observed))
        for g in observed:
            signature_id = g["digest"]
            require(
                re.fullmatch(r"[a-f0-9]{64}", signature_id) and signature_id not in seen,
                "distinct input digest",
            )
            seen.add(signature_id)
            n = g["order"]
            require(all(len(rows[i]["seq"]) == n for i in g["members"]), "input dimensions")
            if name != "test":
                require("patterns" not in g, "test targets only")
                continue
            members = g["members"]
            values = bounds(g["patterns"], len(members))
            require(
                values["eligible"] == max(n - gap, 0) * max(n - gap + 1, 0) // 2,
                "eligible pair count",
            )
            for j, i in enumerate(members):
                positives = sum(count for bits, count in g["patterns"] if bits & (1 << j))
                target = certificate["contacts"]["rows"][i]
                require(
                    target == dict(order=n, eligible=values["eligible"], positives=positives),
                    "case pattern census",
                )
            groups.append(dict(members=members, order=n, **values))
    totals = {
        k: sum(g[k] for g in groups)
        for k in (
            "eligible",
            "positive",
            "union",
            "common",
            "conflict",
            "minimum_errors",
            "hits_at_zero_false_calls",
            "calls_at_full_recall",
        )
    }
    controls = {}
    for study, folder in (("primary", "locked-public-l4"), ("range", "locked-range-l4")):
        controls[study] = []
        for seed in read(PLAN / "acceptance.json")["training"]["seeds"]:
            source = read(ROOT / folder / f"R1_{seed}.json")["payload"]
            require(source["seed"] == seed and source["split"] == "test", "test cohort")
            cases = source["rows"]
            require(len(cases) == len(official["test"]), "all test cases")
            controls[study].append(dict(seed=seed, **uniform(groups, cases)))
    return dict(splits=split_counts, groups=groups, totals=totals, controls=controls)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", action="store_true")
    args = parser.parse_args()
    evidence = capture()
    diagnostic = derive(evidence, read(ROOT / "certificate.json")["tasks"]["R1"])
    if args.save:
        require(not RECORD.exists(), "preserve existing input census")
        write(RECORD, evidence)
    else:
        require(evidence == read(RECORD), "regenerated observation and target census")
    print("Distinct inputs by split", {k: v["unique"] for k, v in diagnostic["splits"].items()})
    print("Test counts", diagnostic["totals"])


if __name__ == "__main__":
    main()
