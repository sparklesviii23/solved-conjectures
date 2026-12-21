#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Build a standalone C++20 or SM75 conformance executable."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parent
AUTHOR="(c) 2026 Vlad-Andrei Pomirleanu"

def check(host=False,path=None):
    packet=Path(path or ROOT/"results/phase1/interop.bin")
    release=ROOT/"RELEASE.sha256"
    if release.exists():
        rows={line[66:]:line[:64] for line in release.read_text().splitlines() if not line.startswith("#")}
        for fn in (packet,ROOT/"native/sm75.cu",ROOT/"native/lifting.hpp",Path(__file__).resolve()):
            if hashlib.sha256(fn.read_bytes()).hexdigest()!=rows['results/phase1/interop.bin' if fn==packet else fn.relative_to(ROOT).as_posix()]:
                raise ValueError("Conformance source changed")
    compiler=shutil.which("c++" if host else "nvcc")
    if not compiler:
        raise SystemExit("SM75 compilation requires nvcc. --host verifies portable references only.")
    work=ROOT/".work"
    work.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=work) as folder:
        exe=Path(folder)/"check"
        flags=["-x","c++","-ffp-contract=off"] if host else ["-arch=sm_75","--fmad=false"]
        subprocess.run([compiler,"-O3","-std=c++20",*flags,"native/sm75.cu","-o",str(exe)],cwd=ROOT,check=True)
        data=json.loads(subprocess.check_output([str(exe),str(packet)]))
    if (data["sm"]!=(0 if host else 75) or data["author"]!=AUTHOR or data["changed_bits"] or
        data["changed_cuts"] or not 0<=data["max_ppm"]<10 or data["cases"]<8):
        raise ValueError("Conformance failed")
    return data

if __name__=="__main__":
    cli=argparse.ArgumentParser()
    cli.add_argument("--host",action="store_true",help="Verify host arithmetic only")
    opt=cli.parse_args()
    print(json.dumps(check(opt.host),sort_keys=True))
