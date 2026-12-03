"""Finite split of the coupled-model minimiser, written in search-leader JSON format."""
import json,sys
from pathlib import Path
import numpy as np
from coupled import model,real_frame
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"search")); import adversarial as adv
x=np.load(here/"coupled_best_coupled_0.npy"); P,lib,R,ds,mm=model(x)
best=None
for t in [float(a) for a in sys.argv[1:]]:
    rays=adv.project(real_frame(R,ds,t)); out=adv.proposal(rays,record_dual=True)
    print(t,out["clock"],out["min_singular"],out["min_gap"])
    if best is None or out["clock"]<best["clock"]: best=out
(here/"coupled-frame.json").write_text(json.dumps(best,separators=(",",":")))
