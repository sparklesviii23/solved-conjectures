"""Optional spectral localizers coupling the costs of two labels."""

from fractions import Fraction as F
from itertools import permutations
from math import prod

from model_v2 import Poly, add_affines, atom, canonical, moment_name
from model_v3 import relabel


def nonnegative(monomial):
    signed = {"b", "bppa", "bpaa", "baaa"}
    parity = set()
    for term in monomial:
        if term[0] in signed:
            parity.symmetric_difference_update((term,))
    return not parity


def localization_rows(model, form, anchor, prefix, law=None):
    """Generate pointwise localizers without adding unsupported connected moments."""

    multipliers = {()}
    for monomial in model["monomials"].values():
        labels = sorted({label for _, *inds in monomial for label in inds})
        for term in set(monomial):
            if term[0] != anchor:
                continue
            rest = list(monomial)
            rest.remove(term)
            outside = set(labels) - set(term[1:])
            orientations = permutations(term[1:]) if anchor == "z" else (term[1:],)
            for first,second in orientations:
                for tail in permutations(sorted(outside)):
                    rename = {label:i for i,label in enumerate((first,second,*tail))}
                    multiplier = relabel(rest, rename)
                    if nonnegative(multiplier):
                        multipliers.add(multiplier)
    rows = {}
    seen = set()
    for multiplier in sorted(multipliers):
        polynomial = Poly({multiplier:F(1)})
        terms = []
        for term, coefficient in (form*polynomial).items():
            name = moment_name(canonical(term))
            if name in model["bounds"]:
                terms.append({name:coefficient})
                continue
            if law is None or not all(kind in {"p","s","g","q"} and len(labels) == 1
                                      for kind,*labels in term):
                break
            labels = sorted({label for _,label in term})
            groups = [[kind for kind,index in term if index == label] for label in labels]
            value = prod(sum(row["p"]*prod(row[kind] for kind in group) for row in law)
                         for group in groups)
            terms.append({"const":coefficient*value})
        else:
            expression = add_affines(*terms)
            signature = tuple(sorted(expression.items()))
            if signature in seen:
                continue
            seen.add(signature)
            name = "*".join(kind+"".join(map(str,inds)) for kind,*inds in multiplier) or "one"
            rows[prefix+"-"+name] = [[expression]]
    return rows




def cost_overlap_rows(model, law=None):
    """Localize the rank-two von Neumann inequality in the supported basis."""
    form = atom("s", 0)*atom("s", 1) + atom("g", 0)*atom("g", 1) - 2*atom("z", 0, 1)
    return localization_rows(model, form, "z", "vx-cost-overlap", law)


def contact_geometry(model, law=None):
    """Generate oriented contact bounds and exact rank-two Cayley-Hamilton rows."""
    s,S,g,G,q = (atom(kind,i) for kind,i in (("s",0),("s",1),("g",0),("g",1),("q",1)))
    x,a,e,z = (atom(kind,0,1) for kind in ("x","a","e","z"))
    forms = (
        ("overlap-upper", "z", (s+g)*(S-a)-2*z),
        ("overlap-lower", "z", 2*z-(s-g)*(S-a)),
        ("rayleigh-upper", "a", (S+G)*(1-x)-2*a),
        ("rayleigh-lower", "a", 2*a-(S-G)*(1-x)),
        ("square-upper", "e", (S+G)*a-2*e),
        ("square-lower", "e", 2*e-(S-G)*a),
    )
    blocks = {}
    for name, anchor, form in forms:
        blocks.update(localization_rows(model, form, anchor, "vx-"+name, law))
    polynomial = 2*e-2*S*a+(S*S-q)*(1-x)
    equalities = {name:block[0][0] for name,block in localization_rows(
        model, polynomial, "e", "vx-rank-two-identity", law
    ).items()}
    return equalities, blocks
