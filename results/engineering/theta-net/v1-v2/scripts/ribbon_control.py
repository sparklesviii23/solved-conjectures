# (c) 2026 Vlad-Andrei Pomirleanu
"""Fit each task on its own training inputs. Recompute controls before enrollment."""

import sys
from pathlib import Path
from dataclasses import replace
from grouping import grouped,split_rows
from inputs import AUTHOR,serialize
from contact_control import observations,fit,count_masses
from stem_control import distances,fit as fit_stem
from theta.config import Config
from seal import LOCK

FILE = Path("protocol/ribbon.json")


def learn(task,train,cfg=Config(),extra=()):
    if not train or min(r["fold"] for r in train)<0:
        raise ValueError("Invalid training subset")
    base_cfg=cfg
    # Estimate the primary ensemble before applying conservative seam completion.
    cfg = replace(cfg,short_completion=(),medium_completion=())
    records = [list(distances(r,cfg)) for r in train]
    helix = fit_stem(records,cfg.local_screw_fit)
    shape = tuple(helix["shape"])
    base = replace(cfg,short_shape=shape,medium_shape=shape,ribbon_fit=False)
    # Keep the query width for each length regime.
    penalties = dict(short=cfg.short_reg,medium=cfg.medium_reg)
    penalties.update({str(q):q for q in extra})
    sample,coefficients = {},{}
    masses = count_masses(train) if cfg.wide_correction else [1.]*len(train)
    for k,reg in penalties.items():
        wide = cfg.short_read_all if k=="short" else cfg.read_all
        if wide not in sample:
            current = replace(base,short_read_all=wide,read_all=wide)
            sample[wide] = [dict(observations(r,current,cfg.wide_correction),mass=m)
                            for r,m in zip(train,masses,strict=True)]
        entries = sample[wide]
        width = entries[0]["feature"].shape[-1]
        if cfg.wide_correction:
            cols = entries[0]["cut"][-1]
            ordinary = fit(entries,cols,reg)
            diverse = fit(entries,width,cfg.diverse_reg,balanced=True)
            a,b = ((cfg.short_primary,cfg.short_diverse) if k=="short" else
                   (cfg.medium_primary,cfg.medium_diverse))
            weights = b*diverse
            weights[:cols] += a*ordinary
        else:
            weights = fit(entries,width,reg)
        coefficients[k] = weights.tolist()
    result=dict(shape=list(shape),coefficients=coefficients,groups=[r["key"] for r in train],
                training_error=helix["loss"],ridge=penalties,task=task)
    if base_cfg.body_response and base_cfg.contour_steps:
        from ribbon_motion import collect,solve
        control=replace(base_cfg,body_response=False)
        terms=collect(task,train,control,result)
        choices=(control.motion_basis,)
        result["responses"]={key:solve(terms,key,control.motion_smoothing,control.motion_ridge).tolist()
                             for key in choices}
    return result


def scalar_count(controls):
    return sum(len(t["shape"])+sum(map(len,t["coefficients"].values()))+
               sum(map(len,t.get("responses",{}).values())) for t in controls.values())


def build(cfg=Config()):
    tasks = {t:learn(t,grouped(t),cfg) for t in ("R1","Scratch")}
    return dict(author=AUTHOR,partition="train",tasks=tasks)


def verify(write=False):
    expected = build()
    value = serialize(expected)
    if write:
        if LOCK.exists():
            raise ValueError("Enrollment closed")
        FILE.write_text(value)
    if value!=FILE.read_text():
        raise ValueError("Incorrect conditional fit")
    return scalar_count(expected["tasks"])


if __name__=="__main__":
    from pilots import begin
    begin()
    print(verify(sys.argv[1:]==["--write"]))
