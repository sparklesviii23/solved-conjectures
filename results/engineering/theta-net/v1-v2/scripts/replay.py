# (c) 2026 Vlad-Andrei Pomirleanu
"""Restore each selected model in a new local process and recompute its predictions."""

from bootstrap import start, environment, PYTHON

if __name__ == "__main__":
    start()

import fcntl, sys, resource, subprocess, json
from pathlib import Path
import numpy as np
import sitecustomize
from omega import guards
from omega.runtime import setup
from inputs import dataset, read, serialize, AUTHOR
from register import schedule, PREFIX
from evidence import require
from records import check_weights, verify_row
from local_trial import method, score_selection
from seal import verify, LOCK

TARGET = Path("results/replay.json")


def restore(key, development=False):
    require(key in schedule())
    if development:
        require(not LOCK.exists())
        folder = Path(".cache/checks") / key
    else:
        verify()
        folder = PREFIX / key
    r = read(folder / "result.json")
    if key.startswith(("scale_","ribbon_")):
        return restore_scale(key,r,folder)
    require(r["split"] == ("val" if development else "test"))
    task, name, seed = key.split("_")
    path = folder / "weights.npz"
    check_weights(r, path)
    o = setup("metal")
    tr = method(o, task, name, int(seed))
    state = tr.snapshot()
    with np.load(path, allow_pickle=False) as saved:
        require(
            saved.files == list(state)
            and all(tuple(state[k].shape) == saved[k].shape for k in saved.files)
        )
        w = {k: o.array(saved[k]) for k in saved.files}
    data = dataset(task, include_test=not development)
    samples = 0
    byte_changes = 0
    worst = 0.0
    views = [("full", r["evaluation"], data[r["split"]])]
    views.extend((mode,view,data[r["split"]]) for mode,view in r.get("ablations",{}).items() if mode!="full")
    views.extend((mode,view,data["val"]) for mode,view in r.get("validation_ablations",{}).items())
    for mode, view, examples in views:
        for e, row in zip(examples, view["rows"], strict=True):
            block = tr.prepare(e) if mode == "full" else tr.prepare(e, mode)
            x, a = tr.predict(block, w)
            saved = np.asarray(row["coordinates"], dtype=x.dtype)
            require(saved.shape == x.shape and np.isfinite(x).all(), "Replay coordinates")
            diff = float(np.max(np.abs(saved - x)))
            worst = max(worst, diff)
            if x.tobytes() != saved.tobytes():
                byte_changes += int(np.count_nonzero(np.frombuffer(x.tobytes(),"u1")!=np.frombuffer(saved.tobytes(),"u1")))
            require(a == row["aux"], "Replay sheet")
            verify_row(dict(row, coordinates=x.tolist()), e, task, name, mode)
            samples += 1
    # Re-evaluate the exact validation criterion at the selected weights.
    from evaluation import score_one

    chosen = r["trace"][r["best"]]
    if "ablations" in r:
        scores = [v["scores"] for v in r["validation_ablations"]["full"]["rows"]]
    else:
        scores = [score_one(task, tr.predict(tr.prepare(e), w)[0], e) for e in data["val"]]
    require(scores==chosen["validation"] and [score_selection(z,r["criterion"]) for z in scores] == chosen["values"], "Restored criterion")
    if task != "D":
        require(
            float(np.mean([z["rmsd"] for z in scores])) == chosen["validation_rmsd"],
            "Restored RMSD",
        )
    o.sync()
    require(not sitecustomize.ATTEMPTS and sitecustomize.ACTIVE and guards._installed)
    require(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss <= guards.LIMIT)
    require(worst == 0.0 and byte_changes == 0, "Prediction differs after restore")
    return dict(
        job=key,
        checkpoint=r["weights"],
        samples=samples,
        changed=byte_changes,
        maximum=worst,
        charge_usd=0,
        network_disabled=True,
    )


def restore_scale(key,r,folder):
    from records import check_prediction
    from register import CALIBRATION
    from theta.training import Solver
    from theta.model import preprocess
    from words import planted
    from extreme import make
    o = setup("metal")
    o.xp.set_cache_limit(250000000)
    n = r["n"]
    task = "R1" if key.startswith("ribbon_") else "A"
    word = planted(n) if task=="R1" else make(n)
    tr = Solver(o, read(CALIBRATION)["by_task"][task]["logit"],0)
    from local_scale import fields
    pred = tr.predict(preprocess(o,word,task))
    o.sync(pred)
    o.finite(pred)
    require(fields(o,pred)==r["output_digests"],"Scale output fields")
    saved = check_prediction(r,folder)
    for k,data in saved.items():
        new = o.numpy(pred[k])
        require(new.dtype==data.dtype and new.shape==data.shape and new.tobytes()==data.tobytes(),
                "Changed scaling prediction")
    o.sync()
    require(not sitecustomize.ATTEMPTS and sitecustomize.ACTIVE and guards._installed)
    return dict(job=key,checkpoint=r["prediction"],samples=1,changed=0,maximum=0.,
                charge_usd=0,network_disabled=True)


def validate(report, root):
    expected = schedule()
    require(report["author"] == AUTHOR and report["inventory"] == root)
    for key, entry in zip(expected, report["runs"], strict=True):
        r = read(PREFIX / key / "result.json")
        if "evaluation" in r:
            count = len(r["evaluation"]["rows"]) + sum(
                len(v["rows"]) for k,v in r.get("ablations",{}).items() if k!="full"
            ) + sum(len(v["rows"]) for v in r.get("validation_ablations",{}).values())
        else:
            count = 1
        require(
            entry
            == dict(
                job=key,
                checkpoint=r.get("weights",r.get("prediction")),
                samples=count,
                changed=0,
                maximum=0.0,
                charge_usd=0,
                network_disabled=True,
            ),
            "Restore manifest",
        )
    return dict(
        checkpoints=len(expected),
        predictions=sum(e["samples"] for e in report["runs"]),
        changed=sum(e["changed"] for e in report["runs"]),
    )


def replay(root):
    runs = []
    for key in schedule():
        command = [str(PYTHON), "-B", "scripts/replay.py", "--one", key]
        item = json.loads(subprocess.check_output(command, env=environment(), text=True))
        runs.append(item)
        print("Restored", key, item["samples"], flush=True)
    report = dict(author=AUTHOR, inventory=root, runs=runs)
    details = validate(report, root)
    if TARGET.exists():
        require(read(TARGET) == report)
    else:
        with TARGET.open("x") as f:
            f.write(serialize(report))
    return details


if __name__ == "__main__":
    with open(".cache/device.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        require(len(sys.argv) == 3 and sys.argv[1] in ("--one", "--dev"))
        print(serialize(restore(sys.argv[2], sys.argv[1] == "--dev")))
