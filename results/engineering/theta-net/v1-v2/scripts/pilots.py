# (c) 2026 Vlad-Andrei Pomirleanu
"""Serial development runs with an immutable per-run record."""

import fcntl, resource, time, hashlib
from pathlib import Path
import sitecustomize
from omega import guards
from inputs import AUTHOR, serialize
from seal import LOCK
from protect import digest

BASE = Path("results/development")


def fingerprint():
    return hashlib.sha256(
        "".join(
            str(p) + digest(p)
            for p in sorted(
                p
                for d in ("src/theta", "scripts", "core", "native")
                for p in Path(d).rglob("*")
                if p.suffix in (".py", ".cpp")
            )
        ).encode()
    ).hexdigest()


def begin():
    global _lock, _source
    if LOCK.exists():
        raise ValueError("Development closed")
    if not sitecustomize.ACTIVE or sitecustomize.ATTEMPTS:
        raise ValueError("Process boundary")
    _lock = open(".cache/device.lock", "a+")
    fcntl.flock(_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    guards.install()
    _source = fingerprint()


def record(key, payload):
    if LOCK.exists() or sitecustomize.ATTEMPTS or not sitecustomize.ACTIVE:
        raise ValueError("Development boundary")
    item = dict(
        author=AUTHOR,
        experiment=key,
        source=_source,
        split="train/val",
        host="local",
        charge_usd=0,
        network_disabled=True,
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
        time_ns=time.time_ns(),
        **payload,
    )
    with (BASE / (key + ".json")).open("x") as stream:
        stream.write(serialize(item))
