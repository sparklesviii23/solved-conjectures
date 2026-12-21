#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Read-only public verifier. Only the standard library is required for verification."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
import math
import os
import struct
import re
import hashlib
import subprocess
import zlib

ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT/"src"),str(ROOT/"scripts")]
import sitecustomize
from common import OUT, AUTHOR, digest, read
from enrollment import roster, check
from evidence import audit
RELEASE=ROOT/"RELEASE.sha256"
DOCS=("README.md","MATHEMATICS_THETA_TOK.md","RESULTS_THETA_TOK.md","handoff.md","research.md")
EXCLUDED={".work","data",".git",".serena","tmp","__pycache__"}
REJECT=re.compile(r"(?i)\b([a]i|[a]ssistants?|[a]gents?|[g]pt|[c]hatgpt|[o]penai|[c]odex|[c]laude|[l]lms?|[n]eurips|[i]clr|[i]cml|[c]vpr|[a]istats)\b|/[U]sers/")

def files():
    for d,ds,fs in os.walk(ROOT):
        ds[:]=[k for k in ds if k not in EXCLUDED]
        if any((Path(d)/k).is_symlink() for k in ds):
            raise ValueError("Linked directory in public set")
        for key in fs:
            p=Path(d)/key
            if p==RELEASE or key==".DS_Store" or p.suffix==".pyc":
                continue
            yield p

def png_info(p,dark):
    b=p.read_bytes()
    if b[:8]!=b"\x89PNG\r\n\x1a\n":
        raise ValueError("PNG header")
    i=8
    dpi=None
    meta=False
    w=h=0
    while i<len(b):
        n,k=struct.unpack_from(">I4s",b,i)
        body=b[i+8:i+8+n]
        if zlib.crc32(k+body)!=struct.unpack_from(">I",b,i+n+8)[0]:
            raise ValueError("PNG checksum")
        if k==b"IHDR":
            w,h=struct.unpack_from(">II",body)
        if k==b"pHYs":
            u,v,scale=struct.unpack(">IIB",body)
            dpi=round(u*.0254) if u==v and scale else None
        if k in (b"tEXt",b"iTXt") and AUTHOR.encode() in body:
            meta=True
        i+=n+12
    if i!=len(b) or dpi!=300 or not meta or w<2400 or h<1600:
        raise ValueError("Raster coverage")
    return w,h

def validate_set():
    for doc in DOCS:
        if not (ROOT/doc).is_file():
            raise ValueError(f"Missing report {doc}")
    info=read(ROOT/"output/pdf/verification.json")
    assert len(info["plates"])==4
    for i,rec in enumerate(info["plates"],1):
        base=ROOT/"output/pdf"/f"plate_{i}"
        src=base.with_name(base.name+"_light.pdf")
        raw=src.read_bytes()
        assert raw.startswith(b"%PDF-") and b"/FontFile2" in raw and b"HelveticaNeue" in raw
        assert not re.search(rb"/Subtype\s*/Image\b",raw)
        assert rec["images"]==rec["collisions"]==0 and rec["sha256"]==digest(src)
        assert rec["vector"] and rec["fonts_embedded"] and rec["visual_review"]
        for mode in ("light","dark"):
            path=base.with_name(base.name+"_"+mode+".png")
            assert list(png_info(path,mode=="dark"))==rec["pixels"]
            assert rec[mode+"_sha256"]==digest(path)
    for p in files():
        if p.suffix in (".pdf",".png",".npz",".bin"):
            continue
        text=p.read_text()
        if AUTHOR not in text or REJECT.search(text):
            raise ValueError(f"Editorial invariant {p.relative_to(ROOT)}")
    a=audit()
    if read(OUT/"summary.json")!=a:
        raise ValueError("Reconstructed aggregate differs")
    if not sitecustomize.OFFLINE or sitecustomize.REJECTED:
        raise PermissionError("Offline execution")
    return a

def verify():
    if not __debug__:
        raise PermissionError("Assertions must be active")
    if RELEASE.read_bytes()!=roster(files()):
        raise ValueError("Published membership or content changed")
    a=validate_set()
    print("Verified publication",len(list(files())),"files",digest(RELEASE),flush=True)
    print("Scientific exceptions",", ".join(a["misses"]),flush=True)
    return a

def publish():
    if RELEASE.exists():
        return verify()
    validate_set()
    with RELEASE.open("xb") as f:
        f.write(roster(files()))
        f.flush()
        os.fsync(f.fileno())
    return verify()

if __name__=="__main__":
    verify()
