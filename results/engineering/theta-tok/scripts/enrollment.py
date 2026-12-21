# (c) 2026 Vlad-Andrei Pomirleanu
"""An immutable measurement list precedes archive access and numerical evaluation."""
import hashlib
from pathlib import Path
import math
import os
import sys
import time
from common import ROOT, OUT, AUTHOR, LOCK, digest, read, record, checksum

def protected():
    for d in ("native","src","protocol","scripts","tests","results/phase1"):
        for p in (ROOT/d).rglob("*"):
            if p.is_file() and p.suffix not in (".pyc",".pyo") and p.name!=".DS_Store":
                yield p
    for p in ROOT.iterdir():
        if p.is_file() and (p.suffix in (".py",".sh") or p.name==".gitignore"):
            yield p

def roster(files):
    out=[f"# {AUTHOR}\n"]
    for p in sorted(files):
        if p.is_symlink() or not p.is_file():
            raise ValueError(f"Outside inventory {p.name}")
        key=p.relative_to(ROOT).as_posix()
        if "\n" in key or "\\" in key:
            raise ValueError("Invalid name")
        out.append(f"{digest(p)}  {key}\n")
    return "".join(out).encode()

def freeze():
    if LOCK.exists():
        return check()
    if (ROOT/"RELEASE.sha256").exists():
        raise PermissionError("Existing publication")
    q=read(OUT/"phase1/qualification.json")
    validate(q)
    paths=list(protected())
    content=roster(paths)
    if len(paths)<25:
        raise ValueError("Incomplete source list")
    LOCK.parent.mkdir(parents=True,exist_ok=True)
    with LOCK.open("xb") as f:
        f.write(content)
        f.flush()
        os.fsync(f.fileno())
    for path in [*paths,LOCK]:
        path.chmod(path.stat().st_mode&0o555)
    return check()

def check():
    if not LOCK.is_file():
        raise PermissionError("Run --precheck first")
    current=roster(protected())
    if LOCK.read_bytes()!=current:
        raise ValueError("Source or qualification drift")
    return checksum(current)

def validate(q):
    assert q["author"]==AUTHOR and q["tests"]>=2000
    assert q["roundtrip"]["cases"]>=10000 and q["roundtrip"]["changed_bits"]==0
    assert q["causal"]["changed_bits"]==q["discrete"]["changed_cuts"]==0
    assert len(set(q["corruption"]))==len(q["corruption"])>=350
    assert not q["universal_shift_gate"] and q["shifts"]["witness"]["matches"]==0
    assert q["parity"]["peak_ppm"]<10 and q["parity"]["fit_steps"]==160
    assert max(q["gradient"][k] for k in ("grad_ppm","adam_ppm"))<10
    assert q["host"]["sm"]==0 and q["host"]["max_ppm"]<10
    assert q["offline"] and q["packet_sha256"]==digest(OUT/"phase1/interop.bin")

def compare(a,b,name=""):
    """Timing and sampled allocation traces are observations, never equality targets."""
    ignore={"memory","peaks","input_peak","inference_peak","elapsed","seconds","acquire_s",
            "encode_rate","decode_rate","encode_sites_s","decode_sites_s","encode_bytes_s",
            "decode_bytes_s","sites_s","rtf","seconds_encode","seconds_decode","rate",
            "device_bytes","measured_peak","pass_seconds"}
    if isinstance(a,dict):
        if set(a)!=set(b):
            raise ValueError(f"Replay fields {name} {set(a)^set(b)}")
        for k in a:
            if k not in ignore and not k.endswith("_s"):
                compare(a[k],b[k],name+"/"+k)
    elif isinstance(a,(list,tuple)):
        if len(a)!=len(b):
            raise ValueError("Replay coverage "+name)
        for i,(x,y) in enumerate(zip(a,b)):
            compare(x,y,name+f"/{i}")
    elif isinstance(a,float):
        if not math.isclose(a,b,abs_tol=1.e-7,rel_tol=1.e-6):
            raise ValueError("Replay tolerance "+name)
    elif a!=b:
        raise ValueError("Replay mismatch "+name)
