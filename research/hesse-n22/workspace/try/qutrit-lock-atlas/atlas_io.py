"""Common frame and numerical result I/O. Archive imports are read-only."""
import os
import sys
from pathlib import Path
sys.dont_write_bytecode = True
for key in ("RAYON_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"
import json
import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

def frames():
    for name in ("corpus", "geodesics"):
        with np.load(DATA / (name + ".npz"), allow_pickle=False) as z:
            for i, fid in enumerate(z["frame_id"]):
                n = int(z["n"][i])
                yield str(fid), z["rays"][i, :n], z["weights"][i, :n]

def clean(value):
    if isinstance(value, dict):
        return {k: clean(v) for k, v in value.items()}
    if isinstance(value, (list, tuple, np.ndarray)):
        return [clean(x) for x in value]
    if isinstance(value, (float, np.floating)):
        return float(value) if np.isfinite(value) else None
    if isinstance(value, np.integer):
        return int(value)
    return value

def dump(path, value):
    tmp = path.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(clean(value), allow_nan=False) + "\n")
    tmp.replace(path)
