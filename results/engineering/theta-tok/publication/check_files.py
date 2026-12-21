#!/usr/bin/env python3
# (c) 2026 Vlad-Andrei Pomirleanu
"""Exercise the actual file entry point across frame boundaries and validate public links."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from bootstrap import bind
bind()

import random
import tempfile
import re
import subprocess
from common import ROOT, OUT, reserve, AUTHOR, run_guarded, digest
from verify_published import files

def smoke():
    rng=random.Random(631)
    count=bad=0
    with tempfile.TemporaryDirectory(dir=ROOT/".work") as d:
        folder=Path(d)
        cmd=[sys.executable,"-B",str(ROOT/"theta_tok.py")]
        for kind,stride,flags in (("bytes",1,[]),("bytes",1,["--ans"]),("words",4,[]),
                                  ("wave",2,[]),("xyz",12,[])):
            for n in (0,1,(1<<18)+37):
                original=folder/f"in-{count}"
                tape=folder/f"tape-{count}"
                destination=folder/f"out-{count}"
                original.write_bytes(rng.randbytes(n*stride))
                subprocess.run([*cmd,"encode",original,tape,"--type",kind,*flags],check=True)
                subprocess.run([*cmd,"decode",tape,destination],check=True)
                assert digest(original)==digest(destination)
                count+=1
                if n>1:
                    spoiled=bytearray(tape.read_bytes())
                    spoiled[-1]^=1
                    damaged=folder/f"damaged-{count}"
                    damaged.write_bytes(spoiled)
                    rejected=folder/f"rejected-{count}"
                    ret=subprocess.run([*cmd,"decode",damaged,rejected],capture_output=True,check=False)
                    assert ret.returncode and b"File closure" in ret.stderr
                    assert not rejected.exists() and not rejected.with_name(rejected.name+".part").exists()
                    ret=subprocess.run([*cmd,"decode",tape,original],capture_output=True,check=False)
                    assert ret.returncode and b"FileExistsError" in ret.stderr
                    assert digest(original)==digest(destination)
                    bad+=2
    print(count,"command-line inversions,",bad,"failed closures and overwrites rejected")

def publication():
    import numpy as np
    local=0
    objects=0
    for p in files():
        if p.suffix==".md":
            for key in re.findall(r"\[[^\]]+\]\(([^)]+)\)",p.read_text()):
                if key.startswith("https://"):
                    continue
                path=key.split("#",1)[0]
                dst=(p.parent/path).resolve() if path else p
                assert dst.is_relative_to(ROOT) and dst.exists(),(p.name,key)
                local+=1
        if p.suffix==".npz":
            with np.load(p,allow_pickle=False) as data:
                assert str(data["author"])==AUTHOR
            objects+=1
        if p.suffix==".bin":
            with p.open("rb")as f:
                assert AUTHOR.encode() in f.read(64),p.name
            objects+=1
    print("Valid local document links",local,"attributed binary packets and checkpoints",objects)

if __name__=="__main__":
    reserve(96<<20)
    if "--worker" in sys.argv:
        smoke()
    elif "--links" in sys.argv:
        publication()
    else:
        run_guarded([sys.executable,"-B",__file__,"--worker"],"file-smoke")
