# (c) 2026 Vlad-Andrei Pomirleanu
"""Execute one registered local measurement in an isolated process."""

from bootstrap import start

if __name__ == "__main__":
    start()

import fcntl, sys, time, resource, os
from pathlib import Path
import sitecustomize
from omega import guards
from omega.runtime import setup, info
from register import schedule, PREFIX
from inputs import serialize
from seal import verify, LOCK
from local_trial import train
from local_scale import profile


def job(key, dev=None):
    if key not in schedule():
        raise ValueError("Unregistered job")
    if dev and LOCK.exists():
        raise ValueError("Development closed")
    directory = (PREFIX if not dev else Path(".cache/checks")) / key
    directory.mkdir(exist_ok=True, parents=True)
    file = directory / "result.json"
    if file.exists() or directory.joinpath("weights.npz").exists():
        raise FileExistsError(key)
    frozen = verify() if not dev else None
    t = time.time_ns()
    o = setup("metal")
    if info(o)["device"] != "Apple M4 Pro":
        raise RuntimeError("Unexpected device")
    if key.startswith("scale_"):
        rec = profile(o, int(key.split("_")[1]), frozen, directory, dev is not None and dev < 1)
    elif key.startswith("ribbon_"):
        from local_scale import ribbon
        rec = ribbon(o,int(key.split("_")[1]),frozen,directory,dev is not None and dev<1)
    else:
        task, name, seed = key.split("_")
        rec = train(o, task, name, int(seed), directory, frozen, dev)
    o.sync()
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    if not guards._installed or sitecustomize.ATTEMPTS or rss > guards.LIMIT:
        raise RuntimeError("Local guard")
    if not dev and verify() != frozen:
        raise RuntimeError("Code change during run")
    rec["receipt"] = dict(
        job=key,
        host="local",
        start_ns=t,
        end_ns=time.time_ns(),
        pid=os.getpid(),
        memory_limit=guards.LIMIT,
        stop_bytes=guards.STOP,
        cache_cap=250000000 if key.startswith(("scale_","ribbon_")) else guards.CACHE,
        rss_peak=rss,
        combined_peak=guards.high_water,
        watch_seconds=guards.WATCH,
        blocked_events=len(sitecustomize.ATTEMPTS),
        deny_network=sitecustomize.ACTIVE,
        charge_usd=0,
    )
    with file.open("x") as f:
        f.write(serialize(rec))


if __name__ == "__main__":
    with open(".cache/device.lock", "a+") as guard:
        fcntl.flock(guard, fcntl.LOCK_EX | fcntl.LOCK_NB)
        job(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None)
