# (c) 2026 Vlad-Andrei Pomirleanu
"""One bounded Modal worker, with charge reconciliation and shutdown checks.

Use from the project root. Every run needs a unique label and a fixed JSON plan.
"""

import argparse
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

LEDGER = Path("results/modal_ledger.json")
BASE = Path("protocol/previous.json")
CLI = Path(sys.executable).with_name("modal")
CAP = Decimal("11.90637207")
PRIOR = Decimal("7.10637207")


def read(path):
    return json.loads(path.read_text())


def store(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, indent=2, allow_nan=False) + "\n")
    tmp.replace(path)


def query(*args):
    raw = subprocess.check_output(
        [str(CLI), *args, "--json"],
        text=True,
        timeout=60,
        env=dict(os.environ, NO_COLOR="1"),
    )
    return json.loads(re.sub(r"\x1b\[[0-9;]*m", "", raw))


def containers():
    return len(query("container", "list"))


def reconcile(state):
    rows = query(
        "billing", "report", "--start", "2026-12-18", "-r", "h", "--show-resources"
    )
    historical = {r["app_id"]: r for r in read(BASE)["jobs"]}
    for job in state["jobs"]:
        recorded = historical.get(job.get("app_id"))
        if recorded:
            job.update(recorded)
            job.pop("posted_usd", None)
        selected = [r for r in rows if r["object_id"] == job.get("app_id")]
        if selected:
            job["resources"] = selected
            # A long run can span billing intervals. A partial interval report
            # must leave the entire reservation in force until the end posts.
            end = job.get("end_ns")
            reported = (
                max(
                    datetime.fromisoformat(r["interval_start"])
                    .replace(tzinfo=timezone.utc)
                    .timestamp()
                    for r in selected
                )
                + 3600
            )
            posted = sum(Decimal(r["cost"]) for r in selected)
            if recorded:
                if posted != Decimal(str(recorded["billed_usd"])):
                    raise RuntimeError("Historical charge mismatch")
            elif end is not None and end * 1e-9 < reported:
                job["billed_usd"] = str(posted)
                job.pop("posted_usd", None)
            elif "reserve" in job:
                job["billed_usd"] = None
                job["posted_usd"] = str(posted)
    state["running_containers"] = containers()
    state["checked_utc"] = datetime.now(timezone.utc).isoformat()
    state["total_usd"] = None
    if all(j.get("billed_usd") is not None for j in state["jobs"]):
        state["increment_usd"] = str(
            sum((Decimal(j["billed_usd"]) for j in state["jobs"]), Decimal(0))
        )
        state["total_usd"] = str(PRIOR + Decimal(state["increment_usd"]))
    else:
        state["increment_usd"] = None
    store(LEDGER, state)
    print(
        "Containers", state["running_containers"], "USD", state["total_usd"], flush=True
    )
    if state["running_containers"] or (
        state["total_usd"] and Decimal(state["total_usd"]) > CAP
    ):
        raise RuntimeError("Resource gate failed")


def reserve(gpu, timeout):
    # Bound includes startup, request overhead, two cores and 12 GiB of RAM.
    rate = Decimal("0.00032") if gpu == "L4" else Decimal("0.00090")
    return (timeout + 240) * rate + Decimal("0.04")


def gate(state, plan):
    baseline = read(BASE)
    if Decimal(baseline["total_usd"]) != PRIOR or Decimal(state["prior_usd"]) != PRIOR:
        raise RuntimeError("Prior total")
    if any(
        j.get("containers_after") != 0
        or j.get("status") in ("running", "pending", "interrupted")
        for j in state["jobs"]
    ):
        raise RuntimeError("Outstanding job")
    if any(j.get("phase") == plan["name"] for j in state["jobs"]):
        raise ValueError("Duplicate run label")
    if not re.fullmatch("[a-z0-9-]+", plan["name"]):
        raise ValueError("Invalid run label")
    if plan["gpu"] not in ("L4", "A100-80GB") or not 1 <= plan["timeout"] <= 15000:
        raise ValueError("Invalid resource limits")
    if state["running_containers"]:
        raise RuntimeError("Workspace is busy")
    budget = reserve(plan["gpu"], plan["timeout"])

    def cost(j):
        if j.get("billed_usd") is None:
            return Decimal(str(j["reserve"]))
        return Decimal(j["billed_usd"])

    if PRIOR + sum(cost(j) for j in state["jobs"]) + budget > CAP:
        raise RuntimeError("Reservation would exceed the total budget")
    public = plan.get("holdout") or {"R1", "R2"} & set(plan.get("tasks", []))
    if public and sum(
        cost(j)
        for j in state["jobs"]
        if j.get("public") or j.get("phase") in ("sample", "public")
    ) + budget > Decimal("3.87427140"):
        raise RuntimeError("Public benchmark reservation exceeds the sublimit")
    keys = set()
    for key, args, seconds in plan["commands"]:
        if (
            key in keys
            or not re.fullmatch("[a-zA-Z0-9_-]+", key)
            or not 0 < seconds < plan["timeout"]
        ):
            raise ValueError("Invalid command")
        if args[0] not in (
            "gate",
            "padding",
            "remote",
            "capture_graph",
            "omega2.benchmark","omega2.profile","resident",
            "omega.parity",
            "omega.benchmark",
            "omega.profile",
            "omega.probe",
            "pytest",
        ):
            raise ValueError(args)
        keys.add(key)
    return str(budget)


def work(commands):
    import json
    import os
    import subprocess
    import sys
    import time

    start = time.monotonic_ns()
    os.chdir("/work")
    os.environ.update(
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONPATH="/work/src:/work/scripts:/work/base/src:/work/controls:/work/base/protocol",
        OMP_NUM_THREADS="2",
        OPENBLAS_NUM_THREADS="1",
        CUBLAS_WORKSPACE_CONFIG=":4096:8",
    )
    outputs = []
    for key, args, timeout in commands:
        tick = time.monotonic_ns()
        try:
            p = subprocess.run(
                [sys.executable, "-m", *args],
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            if p.returncode:
                entry = dict(
                    status="error",
                    exit_code=p.returncode,
                    error=(p.stdout + p.stderr)[-5000:],
                )
            elif args[0] == "pytest":
                entry = dict(status="complete", output=p.stdout[-2000:])
            else:
                entry = dict(status="complete", payload=json.loads(p.stdout))
        except Exception as exc:
            entry = dict(status="error", error=str(exc)[-2000:])
        entry.update(key=key, duration_ns=time.monotonic_ns() - tick)
        outputs.append(entry)
        print(key, entry["status"], flush=True)
        if entry["status"] == "error" and args[0] in ("pytest", "omega.parity"):
            break
    return outputs, time.monotonic_ns() - start


def check_commands():
    return [
        [
            "legacy",
            ["pytest", "-p", "no:cacheprovider", "-q", "base/tests", "--engine", "cuda"],
            120,
        ],
        [
            "components",
            ["pytest", "-p", "no:cacheprovider", "-q", "tests", "--engine", "cuda"],
            60,
        ],
        ["gate", ["gate", "cuda"], 30],
        ["padding", ["padding", "cuda"], 60],
        ["initial", ["remote", "initial"], 80],
        ["fitted", ["remote", "fitted"], 80],
        ["capture", ["capture_graph"], 45],
    ]


def launch(state, path):
    import modal

    plan = read(path)
    if not plan["name"].startswith("locked-") and (
        plan["commands"] != check_commands()
        or plan.get("tasks")
        or plan["timeout"] != 480
    ):
        raise ValueError("Only preflight commands are enabled")
    locked = plan["name"].startswith("locked-")
    if locked:
        from release_gate import verify

        lock_id = verify()
        if path.resolve() != (Path("analysis/retry") / (plan["name"] + ".json")).resolve():
            raise ValueError("Unexpected locked plan path")
    subprocess.run(["shasum","-a","256","-c","results/retry.sha256"],check=True)
    reconcile(state)
    budget = gate(state, plan)
    dest = Path("results") / plan["name"]
    dest.mkdir(exist_ok=False)
    store(dest / "plan.json", plan)
    image = (
        modal.Image.debian_slim(python_version="3.12")
        .pip_install("torch==2.8.0", "pytest==8.4.2", "numpy==2.3.3")
    )
    image=image.add_local_file("analysis/retry/resident.py","/work/resident.py")
    for folder in ("base/src","base/tests","base/protocol","src","scripts","protocol","tests","controls"):
        image=image.add_local_dir(folder,"/work/"+folder)
    if locked:
        from release_gate import LOCK
        image=image.add_local_file(str(LOCK),"/work/"+str(LOCK))
        if plan.get("holdout"):
            if not read("results/holdout.json")["overlap"]:raise ValueError("Invalid holdout")
            for f in (".cache/holdout.pkl","results/holdout.json"):
                image=image.add_local_file(f,"/work/"+f)
    for f in Path("results").glob("*.npz"):
        image=image.add_local_file(str(f),"/work/"+str(f))
    for task in plan.get("tasks", []):
        if task not in ("A", "D", "R1", "R2"):
            raise ValueError(task)
        data = Path(os.environ["OMEGA_INPUT"]) / (task + ".pkl")
        spec = read(
            Path(
                "protocol/" + ("public" if task.startswith("R") else "design") + ".json"
            )
        )
        if hashlib.sha256(data.read_bytes()).hexdigest() != spec[task]:
            raise RuntimeError("Unverified input")
        image = image.add_local_file(str(data), f"/work/data/jobs/{task}.pkl")
    if plan.get("references"):
        refs = {}
        for prefix in ("val", "challenge") if plan.get("challenge") else ("val",):
            for n in (64, 128, 256):
                f = f".cache/references/{prefix}{n}.npz"
                refs[Path(f).name] = hashlib.sha256(Path(f).read_bytes()).hexdigest()
                image = image.add_local_file(f, "/work/" + f)
        if (
            locked
            and refs != read(Path("results/locked-m4/manifest.json"))["references"]
        ):
            raise RuntimeError("Reference hash mismatch")
    if plan.get("scaledata"):
        image = image.add_local_file("protocol/scaledata.py", "/work/src/scaledata.py")
    app = modal.App("omega2-" + plan["name"])
    worker = app.function(
        image=image,
        gpu=plan["gpu"],
        cpu=(2, 2),
        memory=(12288, 12288),
        timeout=plan["timeout"],
        startup_timeout=180,
        max_containers=1,
        min_containers=0,
        scaledown_window=2,
        retries=0,
        serialized=True,
    )(work)
    hashes = {
        str(p): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in sorted(Path("src/omega2").glob("*.py"))
    }
    store(dest / "source.json", hashes)
    if locked:
        store(
            dest / "manifest.json",
            dict(
                lock_sha256=lock_id, references=refs if plan.get("references") else {}
            ),
        )
    job = dict(
        gpu=plan["gpu"],
        phase=plan["name"],
        workers=1,
        retries=0,
        timeout_s=plan["timeout"],
        reserve=budget,
        billed_usd=None,
        public=bool(plan.get("holdout") or {"R1", "R2"} & set(plan.get("tasks", []))),
        status="pending",
    )
    try:
        with app.run(detach=True):
            job.update(app_id=app.app_id, start_ns=time.time_ns())
            state["jobs"].append(job)
            state["total_usd"] = None
            state["running_containers"] = None
            store(LEDGER, state)
            call = worker.spawn(plan["commands"])
            job.update(call_id=call.object_id, status="running")
            store(LEDGER, state)
            print("Started", job["phase"], job["app_id"], flush=True)
            while True:
                try:
                    outputs, duration = modal.FunctionCall.from_id(job["call_id"]).get(
                        timeout=120
                    )
                    break
                except TimeoutError:
                    if (
                        time.time_ns() - job["start_ns"]
                        > (plan["timeout"] + 300) * 10**9
                    ):
                        raise
                except (modal.exception.ConnectionError, OSError):
                    if (
                        time.time_ns() - job["start_ns"]
                        > (plan["timeout"] + 300) * 10**9
                    ):
                        raise
                    time.sleep(5)
            job.update(runtime_ns=duration, end_ns=time.time_ns(), status="completed")
            for row in outputs:
                if row["status"] != "complete":
                    job["status"] = "completed-with-errors"
                print(
                    row["key"], row["status"], row.get("error", "")[-250:], flush=True
                )
                store(dest / (row["key"] + ".json"), row)
            store(LEDGER, state)
    finally:
        if job["status"] in ("pending", "running"):
            job.update(status="interrupted", runtime_ns=None, end_ns=time.time_ns())
        for _ in range(90):
            job["containers_after"] = containers()
            state["running_containers"] = job["containers_after"]
            store(LEDGER, state)
            if not job["containers_after"]:
                break
            time.sleep(2)
        reconcile(state)
        if locked and verify() != lock_id:
            raise RuntimeError("Lock change during remote work")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("plan", nargs="?", type=Path)
    p = parser.parse_args()
    Path(".cache").mkdir(exist_ok=True)
    with open(".cache/modal.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        state = read(LEDGER if LEDGER.exists() else BASE)
        if p.plan is None:
            reconcile(state)
        else:
            launch(state, p.plan)


if __name__ == "__main__":
    main()
