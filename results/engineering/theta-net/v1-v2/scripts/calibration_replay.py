# (c) 2026 Vlad-Andrei Pomirleanu
"""Reconstruct the numerical control regressions from training-only coordinates."""

from dataclasses import replace
from pathlib import Path
import numpy as np
from omega.runtime import setup
from inputs import dataset,read
from protect import digest
from theta.model import prepare,forward
from theta.config import Config
from axis_study import basis,fit
from response_r2 import features,projection,regression


def check(o,task,folder=Path("controls/states")):
    cfg=replace(Config(),refinement=0,local_refinement=0,axis_steps=0,span_steps=3,span_softening=.8,span_depth=4,span_ridge=1.,span_link=.4,bond_rule=())
    tag="axes1" if task=="A" else "tangent1"
    base=Path("results/development")
    record=read(base/(tag+".json"))
    if task=="A":
        cfg=replace(cfg,alpha=record["alpha"],tether=record["tether"])
    entries=dataset(task)["train"]
    bias=read("protocol/prior.json")["by_task"][task]["logit"]
    batch=[]
    states={}
    for name in record["states"]:
        path=folder/(name+".npz")
        h=digest(path)
        if h!=read(base/(name+".json"))["state"]:
            raise ValueError("Invalid training state")
        with np.load(path,allow_pickle=False) as archive:
            weights=o.convert(dict(archive))
        states[name]=h
        for e in entries:
            b=prepare(e,task,cfg)
            q=forward(o,weights,o.convert(b),bias,cfg=cfg)
            x=o.numpy(q["X"]).copy()
            if task=="A":
                batch.append((e,basis(x,b)))
            else:
                d0=o.numpy(q["d0"]).copy()
                ell=d0+cfg.bond_blend*(b["covalent"]-d0)
                m=b["bond"].astype("f")
                f=features(x,m,e["feats"][:,0:1].astype("f"),d0)
                y=e["X"].astype("f")
                y=y-y.mean(0)
                batch.append((x,m,ell,y,f,projection(x,m,f)))
    if task=="A":
        coeff=fit(batch,6,.1)
        expected=Config().axis_rule
    else:
        coeff=regression(batch,16,.1)
        expected=Config().bond_rule
    error=np.max(np.abs(coeff-np.asarray(expected)))
    delta=np.count_nonzero(coeff.astype("f").view("u4")!=np.asarray(expected,"f").view("u4"))
    return dict(task=task,experiment=tag,training=len(entries),terms=len(batch),states=states,
                coefficients=coeff.tolist(),maximum=float(error),changed=int(delta))


def controls(folder):
    o=setup("metal")
    o.xp.set_cache_limit(250000000)
    return {t:check(o,t,folder) for t in ("A","R2")}



STATES = Path("controls/states")


def verify(recompute=False):
    """Check the state inventories. Repeat all estimates on request."""
    from inputs import AUTHOR
    import zipfile
    base = Path("results/development")
    reference = read(base/"responses1.json")["reconstruction"]
    names = set()
    for task,tag,coeff in (("A","axes1",Config().axis_rule),("R2","tangent1",Config().bond_rule)):
        entry=reference[task]
        expected=read(base/(tag+".json"))["states"]
        counts=len(dataset(task)["train"])
        if (entry["task"]!=task or entry["experiment"]!=tag or set(entry["states"])!=set(expected)
            or len(expected)!=3 or entry["training"]!=counts or entry["terms"]!=counts*3
            or tuple(entry["coefficients"])!=coeff or entry["maximum"]!=0. or entry["changed"]!=0):
            raise ValueError("Invalid training response register")
        for key in expected:
            path=STATES/(key+".npz")
            h=digest(path)
            if h!=entry["states"][key] or h!=read(base/(key+".json"))["state"]:
                raise ValueError("Training response state digest")
            with zipfile.ZipFile(path) as check:
                if check.comment!=AUTHOR.encode():
                    raise ValueError("State provenance")
            names.add(path)
    if names!=set(STATES.iterdir()):
        raise ValueError("Training response inventory")
    if recompute:
        import fcntl
        with open(".cache/device.lock","a+") as guard:
            fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
            if controls(STATES)!=reference:
                raise ValueError("Training-only coefficient replay")
    return sum(len(x["coefficients"]) for x in reference.values()) + verify_lengths(recompute) + verify_spectral(recompute)



LENGTH_STATES = Path("controls/lengths")


def verify_lengths(recompute=False):
    """Check training-only observations, sampling order and the full robust solve."""
    import fcntl,zipfile
    from inputs import AUTHOR
    from strain_graph import collect,fit
    base=Path("results/development")
    ref=read(base/"strain1.json")
    key="m29s4.5"
    fit_spec=ref["radial_fits"][key]
    coeff=Config().radial_rule
    if tuple(fit_spec["coefficients"])!=coeff or fit_spec["cols"]!=len(coeff):
        raise ValueError("Radial registration")
    files=set()
    for name in ref["states"]:
        path=LENGTH_STATES/(name+".npz")
        if digest(path)!=read(base/(name+".json"))["state"]:
            raise ValueError("Radial training state")
        with zipfile.ZipFile(path) as check:
            if check.comment!=AUTHOR.encode():
                raise ValueError("Radial state provenance")
        files.add(path)
    if files!=set(LENGTH_STATES.iterdir()):
        raise ValueError("Radial control inventory")
    if recompute:
        with open(".cache/device.lock","a+") as guard:
            fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
            o=setup("metal")
            o.xp.set_cache_limit(250000000)
            base_cfg=replace(Config(),refinement=0,local_refinement=0)
            a,validation,rows=collect(o,ref["states"],LENGTH_STATES,True,base_cfg)
            if validation or len(a)!=ref["pairs"] or rows!=ref["training"]:
                raise ValueError("Radial training cohort")
            v=fit(a,fit_spec["cols"],fit_spec["scale"],fit_spec["ridge"])
            if tuple(v.tolist())!=coeff:
                raise ValueError("Radial fit replay")
    return len(coeff)



def verify_spectral(recompute=False):
    """Reconstruct the twelve D terms and repeat the finite-state regression."""
    import fcntl,zipfile
    from inputs import AUTHOR
    from inspect_state import measures
    from shrink_d import training,response
    base=Path("results/development")
    table=read(base/"frames1.json")["spectral_frames"]["12"]
    c=Config().spectral_rule
    if tuple(table["settings"]["-1"])!=c or len(c)!=12:
        raise ValueError("D metric coefficients")
    path=Path("controls/finite_state.npz")
    ref=read(base/"traces4.json")
    if (digest(path)!=ref["state"] or ref["state"]!=read(base/"traced1.json")["state"]
        or not all(q["passed"] for q in ref["derivatives"]) or len(ref["derivatives"])!=6):
        raise ValueError("Incomplete finite-state control")
    with zipfile.ZipFile(path) as check:
        if check.comment!=AUTHOR.encode():
            raise ValueError("Finite-state provenance")
    if recompute:
        with open(".cache/device.lock","a+") as guard:
            fcntl.flock(guard,fcntl.LOCK_EX|fcntl.LOCK_NB)
            a,b=training(dataset("D")["train"])
            x=response(a,b,len(c),table["ridge"])
            if tuple(x.tolist())!=c:
                raise ValueError("D training regression")
            result=measures("traced1",path,3)
            if any(result[k]!=ref[k] for k in result):
                raise ValueError("Finite-state derivative replay")
    return len(c)
