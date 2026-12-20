"""Trace each fitted comparison to one checkpoint and the same validation examples."""

import hashlib
import math
from datetime import datetime

import numpy as np
from collect import PLAN, ROOT, check_parity, read, require
from fitted import JOBS, LOCK, MODEL, STUDY, check, files, parameters, verify_design
from fitted import ROOT as EXAMPLE
from lock import digest, verify

HOST = ROOT / "locked-fit-m4"


def replay_record(accept, partial):
    design = verify_design()
    plan = read(STUDY)
    registered = read(EXAMPLE / "design.json")
    require(
        design == registered["sha256"] and registered["lock"] == verify(), "fitted study design"
    )
    if partial and not all((ROOT / job / "after.json").exists() for job in JOBS):
        return None
    stamp = check()
    meta = read(MODEL)
    trained = read(EXAMPLE / "training_result.json")
    require(
        meta["training_sha256"] == digest(EXAMPLE / "training_result.json")
        and trained["status"] == "complete",
        "checkpoint training",
    )
    info = parameters()
    require(all(v == meta[k] for k, v in info.items()), "parameter count and digest")
    run = trained["payload"]
    require(
        run["params"] == info["params"] and run["info"]["device"] == "Apple M4 Pro",
        "fit hardware and size",
    )
    require(
        run["split"] == "val"
        and run["task"] == plan["task"]
        and run["seed"] == plan["seed"]
        and run["budget"] == plan["clock_s"]
        and run["budget"] <= run["seconds"] <= run["budget"] + run["worst_step_s"] + 1e-6
        and run["steps"] > 0,
        "fit budget and split",
    )
    require(
        len(run["rows"]) == read(PLAN / "design.json")["splits"]["A"]["val"]["count"],
        "validation scores",
    )
    best = max(run["validation"], key=lambda r: r["objective"])
    require(
        best["step"] == run["best_step"]
        and math.isclose(
            best["objective"],
            math.fsum(r["agreement"] for r in run["rows"]) / len(run["rows"]),
            abs_tol=1e-6,
        ),
        "fit selection and validation repeat",
    )
    before = read(LOCK / "before.json")

    def time(text):
        return datetime.fromisoformat(text).timestamp()

    require(
        time(registered["utc"]) < time(meta["start"]) < time(meta["utc"]) < time(before["utc"]),
        "design, training and measurement order",
    )
    ledger = read(ROOT / "modal_ledger.json")
    folders = [HOST, *[ROOT / k for k in JOBS]]
    source = {
        name: hashlib.sha256(content).hexdigest()
        for name, content in files().items()
        if name.startswith("src/omega/") and name.endswith(".py")
    }
    manifest = read(HOST / "manifest.json")
    require(manifest["lock_sha256"] == stamp, "fitted primary source")
    for p in folders:
        require(
            read(p / "source.json") == source and read(p / "manifest.json") == manifest,
            "same fitted implementation and data",
        )
        local = p == HOST
        planname = "locked-m4" if local else p.name
        study = read(EXAMPLE / (planname + ".json"))
        require(study == read(p / "plan.json"), "measurement design")
        for key, args, seconds in study["commands"]:
            row = read(p / (key + ".json"))
            require(
                row["key"] == key
                and row["status"] == "complete"
                and 0 < row["duration_ns"] <= seconds * 1e9,
                "fitted run " + key,
            )
            parameters_for_case = row["payload"]
            require(
                parameters_for_case["weights_sha256"] == info["arrays_sha256"]
                and parameters_for_case["params"] == info["params"],
                "common fitted parameters",
            )
            require(
                parameters_for_case["validation_index"] == int("challenge" in key),
                "validation case order",
            )
        if not local:
            job = next(j for j in ledger["jobs"] if j.get("phase") == p.name)
            after = read(p / "after.json")
            require(
                digest(p / "after.sha256") == stamp
                and after["lock_sha256"] == stamp
                and after["protected"] == before["protected"]
                and time(before["utc"])
                < job["start_ns"] / 1e9
                < job["end_ns"] / 1e9
                < time(after["utc"]),
                "post-fit lock times",
            )
    parity = {}
    observed = set()
    for cohort, prefix in (("parity", "val"), ("challenge", "challenge")):
        ref = read(HOST / (cohort + ".json"))["payload"]
        for n in accept["parity"]["order"]:
            name = prefix + str(n) + ".npz"
            observed.add(name)
            file = EXAMPLE / "references" / name
            require(digest(file) == manifest["references"][name], "trained reference " + name)
            with np.load(file, allow_pickle=False) as arrays:
                require(float(arrays["loss"]) == ref["rows"][str(n)]["loss"], "fitted loss")
                require(
                    sum(arrays[k].size for k in arrays.files if k.startswith("g_"))
                    == run["params"],
                    "all fitted derivative arrays",
                )
                require(
                    all(np.isfinite(arrays[k]).all() for k in arrays.files if k != "key"),
                    "finite fitted data",
                )
        parity[cohort] = {"M4": check_parity(ref, accept)}
        for hw, path in [
            ("CPU", HOST / ("cpu_challenge.json" if cohort == "challenge" else "cpu.json")),
            ("L4", folders[1] / (cohort + ".json")),
            ("A100", folders[2] / (cohort + ".json")),
        ]:
            data = read(path)["payload"]
            require(
                data["info"]["device"].startswith(
                    {"L4": "NVIDIA L4", "A100": "NVIDIA A100", "CPU": "CPU"}[hw]
                )
                and data["info"]["precision"] == "FP32",
                "reported hardware",
            )
            parity[cohort][hw] = check_parity(data, accept, ref)
    require(set(manifest["references"]) == observed, "fitted reference inventory")
    return dict(
        sha256=meta["sha256"],
        arrays_sha256=meta["arrays_sha256"],
        lock=stamp,
        selection=best,
        steps=run["steps"],
        seconds=run["seconds"],
        params=run["params"],
        seed=run["seed"],
        split=run["split"],
        parity=parity,
    )
