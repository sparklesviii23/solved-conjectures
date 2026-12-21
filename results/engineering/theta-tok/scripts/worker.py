# (c) 2026 Vlad-Andrei Pomirleanu
"""One worker per timed case. Replays compare in memory and leave no measurement writes."""
import os
from pathlib import Path
import sys
import sitecustomize
import common
from common import ROOT, OUT, AUTHOR, LOCK, digest, read
from enrollment import check, compare
from schedule import jobs, name, products

def compared(path,obj,replace=False):
    compare(read(path),dict(obj,author=AUTHOR),Path(path).name)

def main(mode,stage):
    assert sitecustomize.OFFLINE and os.environ.get("TOK_OFFLINE")==str(ROOT)
    assert not sys.flags.optimize
    if stage=="compile":
        from compile_native import build
        return build()
    if stage=="qualification":
        sys.path.insert(0,str(ROOT/"tests"))
        from qualification import run
        if mode=="replay":
            check()
            folder=ROOT/".work/replayed"
            run(folder)
            compare(read(OUT/"phase1/qualification.json"),read(folder/"qualification.json"))
        else:
            if LOCK.exists():
                raise FileExistsError("Already qualified")
            run(OUT/"phase1")
        return
    check()
    if stage.startswith("custody_"):
        from custody_tok import verify
        return verify(stage[8:],store=mode=="run")
    job,=[j for j in jobs() if name(j)==stage]
    k,*args=job
    if mode=="replay":
        common.record=compared
    if k=="inputs":
        from datasets import inputs
        inputs()
    elif k=="fit":
        import byte_bench as b
        if mode=="replay":
            for j in range(6):
                b.restore(j,args[0])
        else:
            b.fit(*args)
    elif k in ("real","scale","step"):
        import byte_bench as b
        {"real":b.domain_bench,"scale":b.scale,"step":b.full_step}[k](*args)
    elif k=="text":
        import language
        if mode=="replay":
            language.rescore(*args,full=True)
        else:
            language.run(*args)
    elif k in ("audiofit","audio"):
        import speech
        if k=="audio":
            speech.run(*args)
        elif mode=="replay":
            speech.restore(*args)
        else:
            speech.fit(*args)
    elif k=="space":
        if args[0] in ("R1","Scratch"):
            import words_eval as op
        else:
            import spatial as op
        op.run(*args)
    else:
        raise ValueError(k)

if __name__=="__main__":
    main(*sys.argv[1:])
    if sitecustomize.REJECTED:
        raise PermissionError("Network request attempted")
