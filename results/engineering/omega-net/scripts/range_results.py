"""Independent range bound, held-out diagnostics and secondary comparison."""

import hashlib
import math
import re
from datetime import datetime
from pathlib import Path

from collect import PLAN, ROOT, collect_seeds, read, require

from range_study import LABEL, LOCAL, STUDY, check, files
from range_study import PLAN as SECOND_PLAN


def obstruction():
    # Bound for the smallest allowed gap and the shortest off-diagonal path.
    gap = 12
    a = gap - 1
    arc = 6 * gap / math.sqrt(1 + 0.12 * a + (a / 6) ** 2)
    prior = 0.35 * arc + 0.65 * 10 * math.sqrt(2)
    ratio = math.hypot(1, 0.88) - 0.88
    require(ratio * prior > 8, "strict obstruction")
    return dict(gap=gap, threshold=8, arc=arc, prior=prior, ratio=ratio, infimum=ratio * prior)


def aggregate(rows):
    results = {}
    for name in ("metric", "score", "coordinates"):
        fields = ("eligible", "available", "calls", "hits", "ranked", "ranked_hits")
        values = {f: 0 for f in fields}
        for v in rows:
            sample = v["range"][name]
            m = (v["N"] - 11) * (v["N"] - 12) // 2
            require(0 <= sample["eligible"] <= m, "stored count")
            require(
                0 <= sample["available"] <= min(sample["eligible"], v["pairs"]), "stored positives"
            )
            require(
                0 <= sample["hits"] <= min(sample["calls"], sample["available"]), "threshold count"
            )
            require(sample["ranked"] == min(sample["eligible"], v["N"]), "ranked count")
            require(
                0 <= sample["ranked_hits"] <= min(sample["ranked"], sample["available"]),
                "rank hits",
            )
            if name == "coordinates":
                require(
                    sample["eligible"] == m
                    and sample["available"] == v["pairs"]
                    and sample["hits"] == v["hits"]
                    and sample["calls"] == v["called"],
                    "same scoring on recovered coordinates",
                )
            if name == "metric" and sample["eligible"] > 0:
                require((v["range"]["minimum"] < 8) == (sample["calls"] > 0), "metric range")
            for f in fields:
                values[f] += sample[f]
        values["precision"] = values["hits"] / values["calls"] if values["calls"] else None
        values["ranked_precision"] = (
            values["ranked_hits"] / values["ranked"] if values["ranked"] else None
        )
        results[name] = values
    results["minimum"] = min(r["range"]["minimum"] for r in rows if "minimum" in r["range"])
    return results


def tests(row):
    require(
        row.get("status", "complete") == "complete" and row.get("exit_code", 0) == 0,
        "range study suite",
    )
    count = re.search(r"(\d+) passed in", row["output"])
    require(
        count and not re.search(r"\d+ (?:failed|skipped|xfailed|errors?)", row["output"]),
        "range study test count",
    )
    return int(count.group(1))


def supplementary(s, partial):
    stamp = check()
    dest = ROOT / LABEL
    result = dict(lock_sha256=stamp, **obstruction())
    if partial and not (LOCAL / "after.json").exists():
        return result
    after = read(LOCAL / "after.json")
    before = read(LOCAL / "before.json")
    for record in (before, after):
        require(
            record["lock_sha256"] == stamp and record["protected"] == s["lock"]["protected"],
            "range lock and protection",
        )
    require(
        (LOCAL / "before.sha256").read_bytes() == (LOCAL / "after.sha256").read_bytes(),
        "unchanged range implementation",
    )
    j = next(job for job in read(ROOT / "modal_ledger.json")["jobs"] if job.get("phase") == LABEL)
    require(
        datetime.fromisoformat(before["utc"]).timestamp() < j["start_ns"] / 1e9
        and datetime.fromisoformat(after["utc"]).timestamp() > j["end_ns"] / 1e9,
        "range lock times",
    )
    sources = {
        name: hashlib.sha256(content).hexdigest()
        for name, content in files().items()
        if name.startswith("src/omega/") and name.endswith(".py")
    }
    require(sources == read(dest / "source.json"), "range source")
    require(read(dest / "manifest.json")["lock_sha256"] == stamp, "application lock")
    plan = read(SECOND_PLAN)
    require(plan == read(dest / "plan.json"), "range plan")
    primary = read(PLAN / "locked-public-l4.json")
    require(
        [c for c in primary["commands"] if c[0].startswith("R1_")] == plan["commands"][1:],
        "matched R1 commands",
    )
    records = []
    for key, args, seconds in plan["commands"]:
        row = read(dest / (key + ".json"))
        require(
            row["key"] == key
            and row["status"] == "complete"
            and 0 < row["duration_ns"] < seconds * 1e9,
            "secondary command " + key,
        )
        if args[0] == "pytest":
            result["tests"] = {"cuda": tests(row)}
        else:
            d = row["payload"]
            require(
                d["info"]["device"] == "NVIDIA L4" and d["info"]["precision"] == "FP32",
                "secondary device",
            )
            records.append(d)
    for engine in ("cpu", "metal"):
        report = read(STUDY / (engine + ".json"))
        require(
            report["lock_sha256"] == stamp and report["engine"] == engine, engine + " range host"
        )
        result["tests"][engine] = tests(report)
    require(len(set(result["tests"].values())) == 1, "secondary test coverage")
    data = collect_seeds(
        "L4_R1",
        records,
        read(PLAN / "acceptance.json"),
        read(PLAN / "design.json"),
        read(PLAN / "public.json"),
    )
    require(data["params"] == s["runs"]["L4_R1"]["params"], "matched parameters")
    data["files"] = [LABEL + "/" + Path(f).name for f in data["files"]]
    result.update(
        run=data,
        observations=[
            dict(
                seed=r["seed"],
                test=aggregate(r["rows"]),
                validation=aggregate(r["validation_controls"]["full"]),
            )
            for r in records
        ],
    )
    return result
