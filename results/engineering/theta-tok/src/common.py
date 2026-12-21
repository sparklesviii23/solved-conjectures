# (c) 2026 Vlad-Andrei Pomirleanu
"""Canonical records and workspace limits. Byte units are decimal unless indicated."""
import ctypes as C
import hashlib
import json
import math
import os
from pathlib import Path
import resource
import shutil
import signal
import subprocess
import sys
import time

AUTHOR = "(c) 2026 Vlad-Andrei Pomirleanu"
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
BUILD = ROOT / ".work/build"
LOCK = OUT / "theta_tok_code_lock/sha256_before_runs.txt"
GB, MIB = 10**9, 2**20
MIN_FREE, DISK, RAM = math.ceil(5.2 * 2**30), 1_100_000_000, 6_500_000_000
_device = {}
_peak = 0

def digest(p):
    with open(p, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def checksum(data):
    return hashlib.sha256(data).hexdigest()

def reject(name):
    raise ValueError(f"Nonfinite value {name}")

def unique(pairs):
    if len(pairs) != len(dict(pairs)):
        raise ValueError("Duplicate key")
    return dict(pairs)

def read(path):
    return json.loads(Path(path).read_text(), parse_constant=reject, object_pairs_hook=unique)

def canonical(obj):
    def scalar(x):
        if type(x).__module__.startswith("numpy") and getattr(x,"ndim",1)==0:
            return x.item()
        raise TypeError(type(x).__name__)
    return json.dumps(obj, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False,default=scalar) + "\n"

def record(path, obj, replace=False):
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    raw = canonical(dict(obj, author=AUTHOR))
    if not replace:
        with p.open("x") as f:
            f.write(raw)
    else:
        dst = p.with_suffix(f".{os.getpid()}.part")
        dst.write_text(raw)
        dst.replace(p)

def workspace():
    logical = allocated = 0
    seen_data = 0
    for d, _, files in os.walk(ROOT):
        for name in files:
            try:
                info = (Path(d) / name).lstat()
            except FileNotFoundError:
                continue
            if Path(d)==ROOT/'data':
                seen_data += info.st_size
            logical += info.st_size
            allocated += info.st_blocks * 512
    # Development profiles obscure payload directory enumeration.
    return max(allocated, logical) + (100_000_000 if not seen_data else 0)

def reserve(extra=0):
    used, free = workspace(), shutil.disk_usage(ROOT).free
    if used + extra > DISK or free - extra < MIN_FREE:
        raise OSError(f"Storage guard {used=} {free=} {extra=}")
    return used, free

def meter(name, value):
    global _peak
    if name in _device and int(value)<=_device[name]:
        return
    _device[name] = max(int(value), _device.get(name, 0))
    _peak = max(_peak, sum(_device.values()))
    if _peak + rss() > RAM:
        raise MemoryError("Resident pages and device allocation")
    fp = os.environ.get("TOK_METER")
    if fp:
        Path(fp).write_text(str(_peak))

def rss():
    return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

def budget():
    return dict(worker_rss=rss(), metal_and_cache=_peak, combined=rss()+_peak)

def child_rss(pid):
    process = C.CDLL(None)
    def recurse(p):
        task = (C.c_uint64 * 64)()
        if process.proc_pidinfo(p, 4, 0, C.byref(task), C.sizeof(task)) < 16:
            return 0
        children = (C.c_int * 256)()
        count = process.proc_listchildpids(p, children, C.sizeof(children))
        return int(task[1]) + sum(recurse(k) for k in children[:max(0, count)] if k > 0 and k != p)
    return recurse(pid)

def run_guarded(arg, tag, save=False):
    """Sample the entire child tree independently of the numerical interpreter."""
    import sitecustomize
    assert sitecustomize.OFFLINE and not sitecustomize.REJECTED
    space, free = reserve(48*MIB)
    peak, high, floor, samples, device = rss(), space, free, 0, 0
    f = ROOT / ".work" / f"peak_{os.getpid()}"
    f.write_text("0")
    t0 = time.monotonic()
    p = subprocess.Popen(arg, cwd=ROOT, start_new_session=True,
                         env=dict(os.environ, TOK_METER=str(f)))
    try:
        while p.poll() is None:
            current = child_rss(p.pid) + rss()
            if samples % 10 == 0:
                used, left = reserve(32*MIB)
                high, floor = max(high, used), min(floor, left)
            raw = f.read_text().strip()
            device = max(device, int(raw) if raw else 0)
            peak = max(peak, current)
            if current + device > RAM - 360*MIB:
                raise MemoryError("Resident and device guard")
            samples += 1
            time.sleep(.04)
        if p.returncode:
            raise subprocess.CalledProcessError(p.returncode, arg)
    except BaseException:
        if p.poll() is None:
            os.killpg(p.pid, signal.SIGKILL)
            p.wait()
        raise
    device = max(device, int(f.read_text() or 0))
    f.unlink()
    used, left = reserve()
    data = dict(stage=tag, controller_rss=rss(), tree_rss=peak, device_and_cache=device, combined=peak+device,
                workspace=max(used, high), free_min=min(floor, left), samples=samples,
                elapsed=time.monotonic()-t0, offline=True)
    if data["combined"] >= RAM:
        raise MemoryError("Measurement limit")
    if save:
        record(OUT / "resources" / (tag + ".json"), data)
    print(f"{tag}  {data['elapsed']:.2f} s  {data['combined'] / 1e6:.1f} MB  "
          f"{data['workspace'] / 1e6:.1f} MB on disk", flush=True)
    return data

def native(name):
    return C.CDLL(str(BUILD / name))

def ptr(a):
    if not a.flags.c_contiguous:
        raise ValueError("Noncontiguous")
    return C.c_void_p(a.ctypes.data)
