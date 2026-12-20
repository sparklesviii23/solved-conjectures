# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed training states and a grid of screened contour projections."""

from dataclasses import replace
from pathlib import Path
import numpy as np
from scipy.spatial.distance import cdist
from theta.model import prepare,forward
from theta.config import Config
from theta.contour_a import factors
from inputs import dataset,read
from evaluation import score_one,class_summary
from omega.runtime import setup
from pilots import begin,record
from protect import digest
import sys


def run(key,names):
    o = setup("metal")
    bias = read("protocol/prior.json")["by_task"]["A"]["logit"]
    val = dataset("A")["val"]
    cfg = replace(Config(),span_steps=0)
    blocks = [o.convert(prepare(e,"A",cfg)) for e in val]
    predictions = {}
    for name in names:
        path = Path(".cache")/(name+".npz")
        if digest(path)!=read(Path("results/development")/(name+".json"))["state"]:
            raise ValueError("Invalid state")
        w = o.convert(dict(np.load(path)))
        predictions[name] = [o.numpy(forward(o,w,b,bias,cfg=cfg)["X"]).copy() for b in blocks]
    table = []
    for span in (1,2,4):
        for ridge in (.10,.30,1.,3.):
            for link in (0.,.40):
                series = {t:[] for t in (0,1,2,4,8)}
                for i,e in enumerate(val):
                    w,d,z = factors(e["feats"],e["chords"],ridge,span,link)
                    for items in predictions.values():
                        start = x = items[i]
                        for step in range(9):
                            if step in series:
                                series[step].append(dict(scores=score_one("A",x,e)))
                            delta = x[:,None]-x[None]
                            factor = w*(d/np.sqrt((delta*delta).sum(2)+1.e-3)-1.)
                            x = x+.92*(z@((factor[...,None]*delta).sum(1)+ridge*(start-x)))
                for t,values in series.items():
                    m = class_summary(values)
                    table.append(dict(depth=span,ridge=ridge,link=link,steps=t,metrics=m,
                                      score=m["agreement"]-.034*m["rmsd"]))
    print("Default",table[0],flush=True)
    for r in sorted(table,key=lambda q:-q["score"])[:8]:
        print(r["depth"],r["ridge"],r["link"],r["steps"],r["metrics"]["rmsd"],
              r["metrics"]["agreement"],r["metrics"]["bond"],flush=True)
    record(key,dict(span_grid=table,states=names))


if __name__=="__main__":
    begin()
    run(sys.argv[1],sys.argv[2:])

