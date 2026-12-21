# (c) 2026 Vlad-Andrei Pomirleanu
from tests import parity,independent
from pathlib import Path

def complete(stage,out,attempt,records,errors):
    if stage in ("integration","final"):
        from tests import portable,integration
        from tests.negative import corruptions
        from checks import DEV
        attempt("registry",integration.registry)
        attempt("portable",portable.check)
        attempt("cpu_reference",independent.witness)
        attempt("ribbon",independent.ribbon)
        attempt("residency",integration.probes)
        attempt("restoration",integration.observations)
        if stage=="final":attempt("proof",integration.proof)
        if stage=="integration":
            attempt("negative",lambda:corruptions(DEV/"run02",DEV/"run04"))
            attempt("proof",integration.proof)
            return
    if stage=="parity":
        attempt("synthetic_directional",independent.predictions)
    attempt("fit",parity.fit)
    for mode in parity.MODES:
        if mode=="fitted" and not records["fit"]:continue
        attempt(mode,lambda:parity.compare_all(out,mode))
    from inputs import read
    for mode in parity.MODES:
        if records.get(mode) and not read(out/(mode+".json"))["passed"]:
            errors.append([mode,"tolerance"])
    if stage=="final" and not errors:
        attempt("negative",lambda:corruptions(out))

def enroll(out):
    from seal import enroll as seal
    from inputs import read
    labels=read(out/"negative.json")["labels"]
    assert len(set(labels))==len(labels)
    return seal(out)
