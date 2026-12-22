# (c) 2026 Vlad-Andrei Pomirleanu
"""Direct field comparison for the large graph and the four-sheet paths."""

import gc,sys
from dataclasses import replace
from omega.runtime import setup
from omega import guards
from pilots import begin,record
from theta.model import preprocess,initialize
from theta.config import Config
from theta.geometry_rows import inference
from words import planted
from extreme import make
from stream_check import changes
from compare import signature


def verify(o,task,n,reference):
    b=preprocess(o,make(n) if task=="A" else planted(n,42),task)
    w=o.convert(initialize(1))
    backup=None
    rows=[]
    for width in (reference,64,2048,4096):
        cfg=replace(Config(),tile_rows=width)
        prediction=inference(o,w,b,-4.,cfg)
        o.finite(prediction)
        host={k:o.numpy(v).copy() for k,v in prediction.items()}
        if backup is None:
            backup=host
        if set(backup)!=set(host):
            raise ValueError("Field set changed")
        errors={k:changes(v,host[k]) for k,v in backup.items()}
        rows.append(dict(width=width,signature=signature(host),bits=errors))
        print(task,n,width,sum(errors.values()),list(k for k in errors if errors[k]),guards.high_water,flush=True)
        del prediction,host
        gc.collect()
        o.xp.clear_cache()
    layout={k:list(v.shape) for k,v in backup.items()}
    return dict(task=task,n=n,sites=n,reference=reference,seed=1,layout=layout,rows=rows)


if __name__=="__main__":
    begin()
    o=setup("metal")
    o.xp.set_cache_limit(250000000)
    rows=[]
    for spec in sys.argv[2:]:
        task,n,width=spec.split("/")
        rows.append(verify(o,task,int(n),int(width)))
        gc.collect()
        o.xp.clear_cache()
    record(sys.argv[1],dict(full_width=rows,combined=guards.high_water,platform="metal"))

