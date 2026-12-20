# (c) 2026 Vlad-Andrei Pomirleanu
"""Shared execution controls for local and accelerator measurements."""

import hashlib
import json
import os
import pickle
import time
from pathlib import Path

from .guards import install
from .ops import Ops


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read(path):
    return json.loads(Path(path).read_text())


def write(path, record):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(record, allow_nan=False, indent=2, sort_keys=True) + "\n")
    tmp.replace(path)


def load(task):
    """Check the approved digest before loading the local binary input."""
    folder = Path(os.environ.get("OMEGA_INPUT", "data/jobs"))
    raw = (folder / (task + ".pkl")).read_bytes()
    name = "public" if task.startswith("R") else "design"
    approved = read("protocol/" + name + ".json")[task]
    if hashlib.sha256(raw).hexdigest() != approved:
        raise ValueError("Invalid input digest for " + task)
    return pickle.loads(raw)


def setup(device):
    install()
    if device in ("metal", "mlx"):
        return Ops("mlx", "metal" if device == "metal" else "cpu")
    if device == "cuda":
        os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")
    o = Ops("torch", device)
    t = o.xp
    t.set_num_threads(2)
    t.set_float32_matmul_precision("highest")
    t.use_deterministic_algorithms(True)
    if device == "cuda":
        t.backends.cuda.matmul.allow_tf32 = False
        t.backends.cudnn.allow_tf32 = False
    return o


def memory(o):
    if o.is_torch:
        if o.device == "cuda":
            return o.xp.cuda.max_memory_allocated()
        return None
    return o.xp.get_peak_memory()


def reset_peak(o):
    if o.is_torch:
        if o.device == "cuda":
            o.xp.cuda.reset_peak_memory_stats()
    else:
        o.xp.reset_peak_memory()


def measure(o, f):
    o.sync()
    start = time.perf_counter_ns()
    v = f()
    o.sync(v)
    duration = (time.perf_counter_ns() - start) / 1e6
    o.finite(v)
    return v, duration


def info(o):
    if o.is_torch:
        platform = o.xp.cuda.get_device_name(0) if o.device == "cuda" else "CPU"
        version = str(o.xp.__version__)
    else:
        platform = o.xp.device_info()["device_name"] if o.device == "metal" else "CPU"
        version = str(o.xp.__version__)
    return dict(
        backend="torch" if o.is_torch else "mlx",
        device=platform,
        version=version,
        precision="FP32",
        host_threads=2,
    )
