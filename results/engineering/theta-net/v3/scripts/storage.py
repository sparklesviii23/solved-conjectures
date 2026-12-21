# (c) 2026 Vlad-Andrei Pomirleanu
"""Finite arrays, canonical digests and archive ownership."""
import hashlib
from pathlib import Path
import numpy as np
import zipfile
from inputs import AUTHOR

def signature(arrays):
    h=hashlib.sha256()
    for k,v in sorted(arrays.items()):
        a=np.asarray(v)
        h.update(k.encode()+str((a.dtype,a.shape)).encode())
        for s in range(0,a.size,1<<18):
            h.update(a.reshape(-1)[s:s+(1<<18)].tobytes())
    return h.hexdigest()

def array_digest(x):
    a=np.require(x,requirements=["C"])
    return hashlib.sha256(memoryview(a).cast("B")).hexdigest()

def save_weights(path,arrays):
    if not arrays or any(not np.isfinite(a).all() for a in arrays.values()):raise ValueError("Nonfinite archive")
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("xb") as f:np.savez(f,**arrays)
    with zipfile.ZipFile(path,mode="a") as z:z.comment=AUTHOR.encode()

def load_weights(path):
    with zipfile.ZipFile(path) as z:
        if z.comment!=AUTHOR.encode() or len(set(z.namelist()))!=len(z.namelist()):
            raise ValueError("Archive ownership or multiplicity")
    with np.load(path,allow_pickle=False) as archive:
        a=dict(archive)
    if not a or any(not np.isfinite(x).all() for x in a.values()):raise ValueError("Invalid archive")
    return a
