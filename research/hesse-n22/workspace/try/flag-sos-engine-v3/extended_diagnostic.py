"""Larger McCormick diagnostic with every represented one-label mean."""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod

from model_v2 import Poly, canonical, moment_name
from model_v3 import (
    COORDINATES, affine, auxiliary_range, build_model, difference, envelope_rows,
    global_box, raw_coordinate_terms, relabel,
)

EXTRAS = {
    "anisotropy": "g0",
    "trace_purity": "q0*s0",
    "F2": "x01*x01",
    "rho": "a01*x01",
}


def label_count(monomial):
    return 1 + max(i for _, *inds in monomial for i in inds)


def local_products(model, v, box, pins=None):
    """Return an opt-in expansion, leaving the tree's default model stable."""
    pins = {} if pins is None else pins
    if not pins.keys() <= EXTRAS.keys():
        raise ValueError("unrecognized additional pinned moment")
    coords = raw_coordinate_terms()
    outer = dict(zip(COORDINATES, global_box(v)))
    intervals = {name: outer[name] if pair is None else tuple(map(F,pair))
                 for name,pair in zip(COORDINATES, tuple(box) + (None,)*(4-len(box)))}
    chosen = set(COORDINATES) | EXTRAS.keys()
    factors = {name:(term,scale,intervals[name],outer[name])
               for name,(term,scale) in coords.items()}
    extended = {name:name for name,term in model["monomials"].items()
                if label_count(term) == 1 and name not in EXTRAS.values()
                and term not in {term for term,_ in coords.values()}}
    extended.update(EXTRAS)
    for name, moment in extended.items():
        term = model["monomials"][moment]
        scale = F(3) if name == "rho" else F(1)
        span = tuple(scale*end for end in auxiliary_range(term,v))
        if name in pins:
            val = F(pins[name])
            if not span[0] <= val <= span[1]:
                raise ValueError(f"extra pin {name} outside {span}")
            selected = (val,val)
        else:
            selected = span
        factors[name] = term, scale, selected, span

    bounds = model["bounds"].copy()
    terms = model["monomials"].copy()
    equalities = model["equalities"].copy()
    blocks = model["blocks"].copy()
    before = set(blocks)

    def mean(term, scale):
        return affine(Poly({term:scale}))

    for name in EXTRAS:
        term, scale, (lo,hi), _ = factors[name]
        value = mean(term, scale)
        if name in pins:
            equalities[f"vx-{name}-pin"] = difference(value, {"const":lo})
        else:
            blocks[f"vx-{name}-lo"] = [[difference(value, {"const":lo})]]
            blocks[f"vx-{name}-hi"] = [[difference({"const":hi}, value)]]

    for a,b in combinations_with_replacement(factors,2):
        if a not in chosen and b not in chosen:
            continue
        if a in COORDINATES and b in COORDINATES:
            continue
        term_a, coeff_a, span_a, physical_a = factors[a]
        term_b, coeff_b, span_b, physical_b = factors[b]
        shift = label_count(term_a)
        product_term = canonical(tuple(sorted(term_a + relabel(
            term_b, {i: i+shift for i in range(label_count(term_b))}))))
        key = moment_name(product_term)
        scale = coeff_a * coeff_b
        if key not in bounds:
            bounds[key] = prod(max(abs(lo),abs(hi)) for lo,hi in (physical_a,physical_b))/scale
            terms[key] = product_term
        x, y = mean(term_a,coeff_a), mean(term_b,coeff_b)
        z = {key:scale}
        prefix = f"vx-{a}-{b}"
        if span_a[0] == span_a[1] or span_b[0] == span_b[1]:
            other, fixed = (y,span_a[0]) if span_a[0] == span_a[1] else (x,span_b[0])
            equalities[prefix+"-product"] = difference(z, other, fixed)
        else:
            for corner,row in envelope_rows(x,y,z,span_a,span_b):
                blocks[prefix+"-"+corner] = [[row]]
            if a == b:
                blocks[prefix+"-square"] = [[{"const":F(1)},x],[x,z]]
    return {
        **model, "bounds":dict(sorted(bounds.items())), "monomials":terms,
        "equalities":equalities, "blocks":blocks,
        "failure_blocks":model["failure_blocks"] | (blocks.keys() - before),
    }


def build_extended(v, mode, box, pins=None):
    return local_products(build_model(v, mode, box), v, box, pins)


def disconnected_components(monomial):
    components = []
    for factor in monomial:
        labels = set(factor[1:])
        joined = [(seen, terms) for seen,terms in components if labels & seen]
        components = [item for item in components if item not in joined]
        components.append((labels.union(*(seen for seen,_ in joined)),
                           [factor, *(term for _,terms in joined for term in terms)]))
    return tuple(canonical(tuple(sorted(terms))) for _,terms in components)


def verify_extended_primal(document):
    """Lift an exact four-axis primal to the additional factorized variables."""
    from verify_flag_sos_v2 import check_primal

    v = F(document["v"])
    mode = document["mode"]
    box = [tuple(map(F, interval)) for interval in document["box"]]
    certificate = document["certificate"]
    moments = {name:F(value) for name,value in certificate["moments"].items()}
    pins = {name:(3 if name == "rho" else 1)*moments[moment]
            for name,moment in EXTRAS.items()}
    expanded = build_extended(v, mode, box, pins)
    new = expanded["bounds"].keys() - moments.keys()
    for name in sorted(new):
        components = disconnected_components(expanded["monomials"][name])
        moments[name] = prod(moments[moment_name(component)] for component in components)
    check_primal({**certificate,"moments":moments}, expanded)
    return {
        "v": str(v), "mode":mode, "box":document["box"],
        "extra_pins":{name:str(value) for name,value in pins.items()},
        "moments":len(expanded["bounds"]), "new_moments":len(new),
        "equalities":len(expanded["equalities"]), "psd_blocks":len(expanded["blocks"]),
    }
