# (c) 2026 Vlad-Andrei Pomirleanu
"""One selected validation score per stated family and one sealed prediction."""
import os,sys,math,gc
from pathlib import Path
from seal import ROOT,CREDIT,LOCK,require_test,read,sha,ensure
from custody import V2,previous
import limits

def attach():
    import schur
    from schur import guards
    ensure('schur.runtime' not in sys.modules and 'schur.datasets' not in sys.modules,'Separate reproduction process')
    sys.path.append(str(V2/'src'))
    schur.__path__.insert(0,str(V2/'src/schur'))
    from schur import runtime
    ensure(runtime.ROOT==ROOT and Path(runtime.__file__).is_relative_to(V2),'Isolated native build')
    # The historical library opens its read-only Metal source relative to its working directory.
    os.chdir(V2)
    runtime.lib()

def score(post=False):
    if post:require_test()
    else:ensure(not LOCK.exists(),'Qualification only')
    previous()
    attach()
    import mlx.core as mx
    from schur.datasets import development,heldout
    from schur.execute import view,predict,loss
    from schur.observations import common
    from schur.runtime import fp,array_id
    from schur.metrics import physical_scores
    from schur import guards
    from v2.geometry import prepare
    from v2.operator import fields,compiled,full
    from contract import prior
    from fitting import checksum
    results=[]
    seed=13
    try:
        if post:
            name='SchurOp-v2-32'
            rec,raw=prior(name,seed)
            w={k:mx.array(a) for k,a in raw.items()}
            e=heldout('N2','aSi',512)
            x=full(prepare(e.obs,name),w)
            record=read(V2/'results/evaluation'/name/'aSi_512.json')
            old=next(r for r in record['samples'] if r['seed']==seed)
            metrics=physical_scores(x,e.ref)
            ensure(old['prediction']==array_id(x) and all(old['scores'][k]==y for k,y in metrics.items()),'Post-lock reproduction')
            results.append(dict(author=CREDIT,model=name,seed=seed,example=e.obs.name,selected=rec['selected'],
                                prediction=array_id(x),scores=dict(author=CREDIT,**metrics)))
        else:
            cases=list(development('N2','val'))
            ensure(len(cases)==6,'Prior validation inputs')
            for name in ('Dense-TriMul','PaiNN','SchurOp-v2-32'):
                rec,raw=prior(name,seed)
                w={k:mx.array(a) for k,a in raw.items()}
                out=[];mx.reset_peak_memory()
                for e in cases:
                    n=len(e.obs)
                    if name=='SchurOp-v2-32':
                        l=prepare(e.obs,name)
                        pred=compiled(name,n,'pred')(w,fields(l))[:n]
                        target=mx.array(l.target(e.ref))[:n]
                    else:
                        v=view(common(e.obs),name)
                        pred=predict(v,w,(),rec['precision'])
                        target=mx.array(e.ref)
                    out.append(float(loss('N2',pred,target)))
                    del pred,target
                    if name!='SchurOp-v2-32':del v
                    guards.charge()
                value=math.fsum(out)/len(out)
                ensure(checksum(w)==rec['selected'] and value==rec['repeat_validation'],
                       f'Prior validation {name} {value} {rec["repeat_validation"]}')
                print('Reproduced',name,value,flush=True)
                results.append(dict(author=CREDIT,model=name,seed=seed,selected=rec['selected'],individual=out,
                                    validation=value,expected=rec['repeat_validation'],active=mx.get_peak_memory()))
                mx.clear_cache();gc.collect()
    finally:os.chdir(ROOT)
    return dict(records=results)
