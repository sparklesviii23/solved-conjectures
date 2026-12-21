#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Build a public-only distribution and an SM75 subset, then verify both after extraction."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

import gzip
import tarfile
import tempfile
import subprocess
from common import ROOT, OUT, reserve, AUTHOR, digest, run_guarded
from verify_published import files, RELEASE, verify

DISTRIBUTION=ROOT/".work/distribution"
SUBSET=(ROOT/"run_rtx2060.sh",ROOT/"verify_rtx2060.py",ROOT/"native/sm75.cu",
        ROOT/"native/lifting.hpp",OUT/"phase1/interop.bin",RELEASE)

def make(name,paths):
    dest=DISTRIBUTION/(name+".tar.gz")
    with tempfile.TemporaryDirectory(dir=DISTRIBUTION)as folder:
        tmp=Path(folder)
        work=tmp/dest.name
        with work.open("wb")as f,gzip.GzipFile(filename="",fileobj=f,mode="wb",mtime=0,compresslevel=6)as g:
            with tarfile.open(fileobj=g,mode="w|",format=tarfile.PAX_FORMAT)as t:
                for p in sorted(paths):
                    assert p.is_file()and not p.is_symlink()
                    info=tarfile.TarInfo(name+"/"+p.relative_to(ROOT).as_posix())
                    info.mtime=0
                    info.mode=0o755 if p.stat().st_mode&0o111 else 0o644
                    info.size=p.stat().st_size
                    with p.open("rb")as src:
                        t.addfile(info,src)
        with tarfile.open(work,mode="r:gz")as t:
            members=t.getmembers()
            assert len(members)==len(paths)
            assert all(p.isfile() and p.name.startswith(name+"/") and ".." not in p.name.split("/") for p in members)
            t.extractall(path=tmp,filter="data")
        directory=tmp/name
        for p in paths:
            assert digest(directory/p.relative_to(ROOT))==digest(p)
        if name=="theta-tok":
            subprocess.run([sys.executable,"-E","-S","-B","verify_published.py"],cwd=directory,check=True)
        else:
            subprocess.run(["./run_rtx2060.sh","--host"],cwd=directory,check=True)
        if dest.exists() and digest(work)!=digest(dest):
            raise FileExistsError("Distribution already exists with different bytes")
        work.replace(dest)
    print(dest.name,len(paths),"files",dest.stat().st_size,"bytes",digest(dest),flush=True)
    return dest

def main():
    reserve(300_000_000)
    if "--worker" not in sys.argv:
        run_guarded([sys.executable,"-B",__file__,"--worker"],"distribution")
        return
    verify()
    DISTRIBUTION.mkdir(exist_ok=True,parents=True)
    packages=[make("theta-tok",[*files(),RELEASE]),make("theta-tok-sm75",SUBSET)]
    result=f"# {AUTHOR}\n"+"".join(f"{digest(p)}  {p.name}\n"for p in packages)
    (DISTRIBUTION/"SHA256SUMS").write_text(result)
    verify()

if __name__=="__main__":
    main()
