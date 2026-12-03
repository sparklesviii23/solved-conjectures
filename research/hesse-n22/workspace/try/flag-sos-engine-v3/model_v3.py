"""Exact rational independent-draw envelopes for the v2 contact moment model."""

from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement
from math import isqrt

from model_v2 import (
    add_affines, atom, canonical, moment_name, scale_affine, token,
    build_model as build_v2,
)

MODES = ("polynomial-free", "7a", "full")
COORDINATES = ("m_c", "m_s2", "qbar", "m_1")


def trace_ratio(v):
    return 3 / (1 - F(v)) - 2


def weight_floor(v):
    """The rational v2 floor on E_mu[c], from Cauchy and the sqrt secant."""
    R = trace_ratio(v)
    root_ceiling = F(isqrt(R.numerator * 10**8 // R.denominator) + 1, 10**4)
    return 4 * root_ceiling / (3 * (1 + root_ceiling)**2)


def global_box(v):
    R = trace_ratio(v)
    dispersion = (R + 1)**2 / (4 * R)
    return ((F(1, 3), F(1)), (F(1), dispersion),
            (F(1, 2), dispersion), (weight_floor(v), F(1)))


def affine(expression):
    return add_affines(*({moment_name(canonical(monomial)) if monomial else "const": coeff}
                         for monomial, coeff in expression.items()))


def relabel(monomial, labels):
    return tuple(sorted(token(kind, *(labels[i] for i in inds)) for kind, *inds in monomial))


def raw_coordinate_polynomials(i):
    p, s, q = (atom(kind, i) for kind in ("p", "s", "q"))
    return 3*p, s*s, q, 3*p*s


def raw_coordinate_terms():
    return {name: next(iter(poly.items()))
            for name, poly in zip(COORDINATES, raw_coordinate_polynomials(0))}


def register_terms(model, expression, v):
    """Register any new disconnected branch moments and their absolute bounds."""
    R = trace_ratio(v)
    for monomial in expression:
        if not monomial:
            continue
        monomial = canonical(monomial)
        name = moment_name(monomial)
        if name in model["bounds"]:
            continue
        count = 0
        trace_degrees = {}
        for kind, i in monomial:
            count += kind == "p"
            trace_degrees[i] = trace_degrees.get(i, 0) + {"p": 0, "s": 1, "q": 2}[kind]
        bound = R**sum(max(0, n - 1) for n in trace_degrees.values()) / 3**count
        model["bounds"][name] = bound
        model["monomials"][name] = monomial


def abs_bound(monomial, v):
    """Bound an auxiliary mean using normalization and pointwise trace bounds."""
    R = trace_ratio(v)
    powers = {}
    bound = F(1)
    for kind, *labels in monomial:
        if kind == "p":
            bound /= 3
        elif kind == "pr":
            bound *= 401
        elif kind == "pu":
            bound *= F(9, 4)
        elif kind.startswith("sym"):
            bound *= 3
        indices = {"s": labels, "g": labels, "q": labels*2, "a": labels[1:],
                   "e": labels[1:]*2, "z": labels}.get(kind, ())
        for i in indices:
            powers[i] = powers.get(i, 0) + 1
    return bound * R**sum(max(0, exponent - 1) for exponent in powers.values())


def auxiliary_range(monomial, v):
    """Enclose supported one-body and disconnected two-body means."""
    if monomial == (("s", 0),):
        return F(1), F(1)
    if monomial == (("x", 0, 1),):
        return F(1, 3), F(1, 3)
    if monomial == (("x", 0, 1), ("x", 0, 1)):
        return F(1, 6), F(1, 3)
    if monomial == (("a", 0, 1), ("x", 0, 1)):
        return F(0), F(1, 4)
    hi = abs_bound(monomial, v)
    signed = {"b", "bppa", "bpaa", "baaa"}
    parity = set()
    for term in monomial:
        if term[0] in signed:
            parity.symmetric_difference_update((term,))
    return (-hi if parity else F(0)), hi


def auxiliary_products(model):
    """Find every stored disjoint product involving one branched quantity."""
    core = raw_coordinate_terms()
    factors = {a: (name, scale) for name, (a, scale) in core.items()}
    seen = {}
    for product, terms in model["monomials"].items():
        labels = {i for _, *inds in terms for i in inds}
        for label in labels:
            local = tuple(term for term in terms if term[1:] == (label,))
            node = factors.get(relabel(local, {label: 0}))
            if not node:
                continue
            rest = tuple(term for term in terms if term[1:] != (label,))
            if not rest or any(label in term[1:] for term in rest):
                continue
            mean = canonical(rest)
            scalar, scale = node
            if mean in factors:
                continue
            name = moment_name(mean)
            if name in model["bounds"]:
                seen[scalar, name, product] = (scalar, mean, product, scale)
    return tuple(seen[key] for key in sorted(seen))


@lru_cache(None)
def base_model(v, mode):
    v = F(v)
    if mode not in MODES:
        raise ValueError(f"unknown v3 model mode {mode!r}")
    model = build_v2(v, "combined-saturated-basis")
    remove = {
        "polynomial-free": ("7a-fixed-gram-recovery", "7b-volume-polar-failure", "7b-exact-polar-failure"),
        "7a": ("7b-volume-polar-failure", "7b-exact-polar-failure"),
        "full": (),
    }
    for name in remove[mode]:
        model["blocks"].pop(name, None)
        model["failure_blocks"].discard(name)
    coords_left = dict(zip(COORDINATES, raw_coordinate_polynomials(0)))
    coords_right = dict(zip(COORDINATES, raw_coordinate_polynomials(1)))
    products = {}
    for a, b in combinations_with_replacement(COORDINATES, 2):
        product = coords_left[a] * coords_right[b]
        register_terms(model, product, v)
        products[a, b] = affine(product)
    model["coordinates"] = {a: (affine(coords_left[a]), products[a, a]) for a in COORDINATES}
    model["coordinate_products"] = products
    model["auxiliary_products"] = auxiliary_products(model)
    model["bounds"] = dict(sorted(model["bounds"].items()))
    return model


def difference(x, y, multiplier=F(1)):
    return add_affines(x, scale_affine(-multiplier, y))


def envelope_rows(x, y, z, a, b):
    """Four inequalities, each represented as a nonnegative affine row."""
    al, au = a
    bl, bu = b
    for name, ai, bi, sign in (("ll", al, bl, 1), ("uu", au, bu, 1),
                               ("ul", au, bl, -1), ("lu", al, bu, -1)):
        row = add_affines(z, scale_affine(-bi, x), scale_affine(-ai, y), {"const": ai*bi})
        yield name, scale_affine(sign, row)


def box_rows(v, mode, box, base=None):
    """Return deterministic (equalities, PSD blocks) with exact coefficients."""
    base = base_model(v, mode) if base is None else base
    outer = global_box(v)
    if len(box) not in (3, 4):
        raise ValueError("expected three or four scalar intervals")
    box = tuple(box) + (None,) * (len(COORDINATES) - len(box))
    intervals = {}
    for name, limits, domain in zip(COORDINATES, box, outer):
        if limits is None:
            continue
        lo, hi = map(F, limits)
        if not domain[0] <= lo <= hi <= domain[1]:
            raise ValueError(f"interval for {name} is outside {domain}")
        intervals[name] = lo, hi
    blocks = {}
    equalities = {}
    for name, (lo, hi) in intervals.items():
        mean, product = base["coordinates"][name]
        if lo == hi:
            equalities[f"v3-{name}-pin"] = difference(mean, {"const": lo})
            equalities[f"v3-{name}-pin-square"] = difference(product, {"const": lo*lo})
        else:
            blocks[f"v3-{name}-lo"] = [[difference(mean, {"const": lo})]]
            blocks[f"v3-{name}-hi"] = [[difference({"const": hi}, mean)]]
            blocks[f"v3-{name}-secant"] = [[difference(
                add_affines(scale_affine(lo+hi, mean), {"const": -lo*hi}), product)]]
            blocks[f"v3-{name}-square"] = [[{"const": F(1)}, mean], [mean, product]]

    def cross(name, x, y, z, a, b):
        if a[0] == a[1] or b[0] == b[1]:
            other, fixed = (y, a[0]) if a[0] == a[1] else (x, b[0])
            equalities[f"v3-{name}-product"] = difference(z, other, fixed)
        else:
            for corner, row in envelope_rows(x, y, z, a, b):
                blocks[f"v3-{name}-{corner}"] = [[row]]

    domain = dict(zip(COORDINATES, outer))
    for (a, b), z in base["coordinate_products"].items():
        if a == b or (a not in intervals and b not in intervals):
            continue
        x, y = (base["coordinates"][name][0] for name in (a, b))
        cross(f"{a}-{b}", x, y, z, intervals.get(a, domain[a]), intervals.get(b, domain[b]))
    for a, aux, z, scale in base["auxiliary_products"]:
        if a not in intervals:
            continue
        auxiliary = moment_name(aux)
        cross(f"{a}-{auxiliary}-{z}", base["coordinates"][a][0], {auxiliary:F(1)},
              {z:scale}, intervals[a], auxiliary_range(aux, v))
    return equalities, blocks


def build_model(v, mode, box, base=None):
    """Add the requested rational coordinate box to an unmodified v2 baseline."""
    v = F(v)
    base = base_model(v, mode) if base is None else base
    equalities, blocks = box_rows(v, mode, box, base)
    return {
        **base,
        "equalities": {**base["equalities"], **equalities},
        "blocks": {**base["blocks"], **blocks},
        "failure_blocks": base["failure_blocks"] | blocks.keys(),
    }
