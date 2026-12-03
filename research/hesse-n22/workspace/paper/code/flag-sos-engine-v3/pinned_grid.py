"""Deterministic trial grid and standalone rational separator replay."""

from fractions import Fraction as F
from itertools import product

from model_v3 import MODES, build_model, global_box
from verify_flag_sos_v2 import check_certificate

V = F(13,20)
MODE = "polynomial-free"


def grid(v):
    """Uniformly reproduce exact trial points spanning plausible frame means."""
    domains = global_box(v)
    values = (
        (F(1,3), F(2,5), F(1,2)),
        (F(1), F(21,20)),
        (F(1,2), F(3,5)),
        (F(1,3), F(2,5)),
    )
    for x in product(*values):
        if all(lo <= a <= hi for (lo,hi),a in zip(domains,x)) and x[1]/2 <= x[2] <= x[1]:
            yield [(a,a) for a in x]
    for x in ((F(1,3), F(1), F(1,2)), (F(2,5), F(21,20), F(3,5))):
        yield [(a,a) for a in x]



def replay(document):
    if document.get("format") != "flag-sos-v3-pinned-grid-1" or F(document["v"]) != V:
        raise ValueError("unexpected pinned-grid certificate")
    cases = document["cases"]
    expected = [[list(map(str, interval)) for interval in box] for box in grid(V)]
    if [case["box"] for case in cases] != expected:
        raise ValueError("pinned-grid case boxes do not match the trial grid")
    smallest = F(1)
    for case in cases:
        box = [list(map(F, interval)) for interval in case["box"]]
        for mode in MODES:
            result = check_certificate(case["certificate"], build_model(V, mode, box))
            if result.margin != F(case["margin"]):
                raise ValueError("pinned-grid margin changed between modes")
            smallest = min(result.margin, smallest)
    return {"v":str(V), "cases_per_mode":len(cases), "modes":list(MODES),
            "smallest_exact_margin":str(smallest)}

