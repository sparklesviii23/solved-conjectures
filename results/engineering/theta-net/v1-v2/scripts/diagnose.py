# (c) 2026 Vlad-Andrei Pomirleanu
"""Transient per-case parity with no retained tensor dump."""

from pathlib import Path
import numpy as np
from compare import fit, cases, capture, signature, MODES, ENGINES
from theta.model import initialize, preprocess
from omega.runtime import setup
from omega.parity import compare
from pilots import begin, record
from inputs import read
import sys


def diagnose(name,args):
    folder = Path(".cache")/name
    folder.mkdir()
    fit(folder)
    trials = []
    for case,task,seed,example,bias in cases():
        if args and case not in args:
            continue
        for mode in MODES:
            w = initialize(seed) if mode=="initial" else dict(np.load(folder/"fitted.npz"))
            values = {}
            for eng in ENGINES:
                o = setup(eng)
                if not o.is_torch:
                    o.xp.set_cache_limit(250000000)
                b = preprocess(o,example,task)
                values[eng] = capture(o,b,w,o.array(example["X"]),bias)
            metrics = []
            for a in ENGINES:
                for b in ENGINES:
                    if a==b:
                        continue
                    check = compare(values[a],values[b])
                    raw = check["outputs"]|{"g_"+k:v for k,v in check["gradients"].items()}
                    worst = max(raw,key=lambda k:raw[k] if raw[k] is not None else float("inf"))
                    metrics.append(dict(pair=[a,b],passed=check["pass_strict"],key=worst,
                                   error=raw[worst],failed=[k for k,v in raw.items() if v is None or v>=1.e-5]))
            high = max(metrics,key=lambda z:z["error"] if z["error"] is not None else float("inf"))
            print(case,mode,high["pair"],high["key"],high["error"],high["failed"][:5],flush=True)
            trials.append(dict(case=case,mode=mode,weights=signature(w),metrics=metrics))
    record(name,dict(training=read(folder/"fit.json"),trials=trials))


if __name__=="__main__":
    begin()
    diagnose(sys.argv[1],set(sys.argv[2:]))

