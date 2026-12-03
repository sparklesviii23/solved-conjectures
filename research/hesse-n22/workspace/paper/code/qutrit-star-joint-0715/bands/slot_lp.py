"""Fit distinguished slot offsets on a continued signed-STAR profile."""
import argparse
import json
from fractions import Fraction as F
from itertools import product
from pathlib import Path

from joint.inherited import inherited
from .continuation import candidate

PRIOR = Path(__file__).resolve().parents[2] / "qutrit-moment-profile"


def fit_scope(profile, scope, retune=False):
    from scipy.optimize import linprog
    from .band_checker import HIGH, LOW, SLOT_NAMES, verify_profile
    from pairs import polynomials

    roles = SLOT_NAMES[scope]
    v, ml, mh = (F(profile[name]) for name in ("v", "ml", "mh"))
    P, S = [list(map(F, profile[name])) for name in ("P", "S")]
    raw, same, *_ = polynomials(v)
    alpha = (1-v)/3
    mu, nu, charge, eta = list(map(F, profile["multipliers"]))
    scale = profile["scale"]
    ordinary = profile["tables"]["ordinary"]
    coefficients = dict(zip(map(tuple, ordinary["nodes"]), ordinary["values"], strict=True))
    cutoff = LOW if scope.startswith("L") else HIGH
    W = sorted(set(P) | ({cutoff} if scope != "all" else set()))
    T = sorted(set(S) | ({ml, mh} if scope != "all" else set()))
    slabs = {role: [] for role in roles}
    for i, j in product(range(len(W)-1), range(len(T)-1)):
        pl, ph = W[i:i+2]
        sl, sh = T[j:j+2]
        a = next(k for k in range(len(P)-1) if P[k] <= pl < P[k+1])
        b = next(k for k in range(len(S)-1) if S[k] <= sl < S[k+1])
        knots = [(a+r,b+t) for r,t in product(range(2), repeat=2)]
        if any(knot not in coefficients for knot in knots):
            continue
        points = {}
        for k, l in product(range(5), repeat=2):
            p, s = pl+(ph-pl)*k/4, sl+(sh-sl)*l/4
            x, y = (p-P[a])/(P[a+1]-P[a]), (s-S[b])/(S[b+1]-S[b])
            mix = ((1-x)*(1-y), (1-x)*y, x*(1-y), x*y)
            points[p,s] = [sum(w*c for w,c in zip(mix, fields, strict=True))
                           for fields in zip(*(coefficients[knot] for knot in knots), strict=True)]
        for role in roles:
            if role in ("outlier","both"):
                if (scope.startswith("L") and ph>LOW) or (scope.startswith("H") and pl<HIGH):
                    continue
            if role in ("minimum","both") and not (ml<=sl<sh<=mh):
                continue
            slabs[role].append((i,j,points))

    witnesses = {}
    tables = {}
    inequality = {}
    for role, cells in slabs.items():
        nodes = {}
        witnesses[role] = (F(10), None, None)
        for i,j,points in cells:
            pl,ph = W[i:i+2]
            sl,sh = T[j:j+2]
            for r,t in product(range(2), repeat=2):
                key = (i+r,j+t)
                sample = W[key[0]], T[key[1]]
                nodes[key] = [round(z) for z in points[sample]]
            for (p,s), point in points.items():
                if s*(1-v+3*v*p)>1+2*v or s*v*(2-3*p)<1-v or p*s+(1-p)*ml>1:
                    continue
                A,B,C,D,lam,_,_ = (z/scale for z in point)
                bound = (raw-v)*s+3*v*same*s*p*p
                bound += 3*(A*(1-p)+B*(F(1,3)-p)+C/3+D*(1-p*s))
                bound += lam*(alpha*s-(F(1,2)-alpha)*mh)+charge*(2*alpha-v*mh/3)
                bound -= nu*(s-1)+F(1,10**12)
                residual = p*bound-mu*(1-9*p)
                inequality[role,p,s] = (residual, 1-9*p, p*(s-1))
                if residual < witnesses[role][0]:
                    witnesses[role] = residual, p, s
        tables[role] = {"nodes": list(nodes), "values": list(nodes.values())}

    counts = [10-len(roles)] + [1]*(len(roles)-1)
    limits = [witnesses[role][0] for role in roles]
    limits[0] = min(limits[0],-mu)
    n = len(roles)
    if retune:
        constraints = [[int(i == roles.index(role)) for i in range(n)] + [float(a),float(b),1]
                       for (role, _, _), (_,a,b) in inequality.items()]
        upper = [float(r) for r,_,_ in inequality.values()]
        constraints.append([1]+[0]*(n-1)+[1,0,0])
        upper.append(float(-mu))
        res = linprog([0]*(n+2)+[-1], A_ub=constraints, b_ub=upper,
                      A_eq=[counts+[0,0,0]], b_eq=[0],
                      bounds=[(None,None)]*(n+3),method="highs")
    else:
        res = linprog([0]*n+[-1],
                      A_ub=[[int(i==j) for j in range(n)]+[1] for i in range(n)],
                      b_ub=list(map(float,limits)), A_eq=[counts+[0]], b_eq=[0],
                      bounds=[(None,None)]*(n+1), method="highs")
    assert res.success
    exact_cap = sum(c*b for c,b in zip(counts,limits,strict=True))/9
    downward = lambda q: F(q.numerator*10**9//q.denominator,10**9)
    upward = lambda q: -downward(-q)
    if retune:
        print(scope, "numeric retuned margin", res.x[-1], flush=True)
    else:
        print(scope, "sampled-offset margin at most", upward(exact_cap), flush=True)
    for role,(residual,p,s) in witnesses.items():
        print(" ",role,"at",p,s,"baseline residual at most",upward(residual),flush=True)
    offsets = [F(str(value)).limit_denominator(10**12) for value in res.x[:n]]
    if retune:
        mu += F(str(res.x[n])).limit_denominator(10**12)
        nu += F(str(res.x[n+1])).limit_denominator(10**12)
    offsets[0] = -sum(offsets[1:])/counts[0]
    data = {**profile,"multipliers":list(map(str,(mu,nu,charge,eta))),"scope":scope,"P":list(map(str,W)),"S":list(map(str,T)),
            "tables":tables,"offsets":dict(zip(roles,map(str,offsets),strict=True))}
    try:
        checked = verify_profile(data)
    except (ArithmeticError, AssertionError, KeyError) as exc:
        print(" ", scope, "exactly rejected:", exc, flush=True)
        return
    out = Path(__file__).resolve().parent / "scoped"
    out.mkdir(exist_ok=True)
    name = "_".join(str(x).replace("/", "-") for x in checked)
    (out / f"{name}.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print(" ", scope, "exactly verified:", checked, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("left", type=F)
    parser.add_argument("right", type=F)
    parser.add_argument("--scope", choices=("all","L-coincident","L-distinct","H-coincident","H-distinct"))
    parser.add_argument("--retune", action="store_true")
    parser.add_argument("--pinched", action="store_true")
    parser.add_argument("--local", action="store_true")
    parser.add_argument("--rescale", action="store_true")
    args = parser.parse_args()
    source = PRIOR / "coupling/high_143-200_33-50_69-100.json"
    profile = candidate(json.loads(source.read_text()), args.left, args.right, pinched=args.pinched, local=args.local, rescale=args.rescale)
    with inherited():
        scopes = [args.scope] if args.scope else [f"{side}-{relation}" for side, relation in product(("L","H"),("coincident","distinct"))]
        for scope in scopes:
            fit_scope(profile, scope, args.retune)


if __name__ == "__main__":
    main()
