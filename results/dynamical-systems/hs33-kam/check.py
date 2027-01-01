"""Recheck the rational Krawczyk test and evaluate the twist two ways."""
from fractions import Fraction as Q
import json
from pathlib import Path
import sys
from flint import arb, ctx, fmpq
import polar
from polar import box, require


def rat(pair):
    a, b = map(Q, pair)
    require(a <= b, "endpoint order")
    return a, b


def add(x, y):
    return x[0]+y[0], x[1]+y[1]


def neg(x):
    return -x[1], -x[0]


def mul(x, y):
    products = [a*b for a in x for b in y]
    return min(products), max(products)


def dot(x, y):
    z = (0, 0)
    for a, b in zip(x, y, strict=True):
        z = add(z, mul(a, b))
    return z


def inside(x, y):
    return y[0] < x[0] <= x[1] < y[1]


def krawczyk(j):
    indices = range(4)
    z = [(Q(t), Q(t)) for t in j["centre"]]
    X = [rat(t) for t in j["X"]]
    C = [[rat(t) for t in r] for r in j["C"]]
    f = [rat(t) for t, in j["F"]]
    require(all(a == b for row in C for a, b in row), "preconditioner not a point")
    require(all(inside(a, b) for a, b in zip(z, X, strict=True)), "centre")
    eye = [[(int(i == k),)*2 for k in indices] for i in indices]
    L = [[rat(row[name]) for row in j["jet"]] for name in ("1000", "0100", "0010", "0001")]
    df = [[add(a, neg(b)) for a, b in zip(col, e)] for col, e in zip(L, eye)]
    E = [[add(eye[i][k], neg(dot(C[i], df[k]))) for k in indices] for i in indices]
    norm = max(sum(max(map(abs, t)) for t in row) for row in E)
    require(norm < 1, "contraction")
    B = [add(X[i], neg(z[i])) for i in indices]
    shift = [add(neg(dot(C[i], f)), dot(E[i], B)) for i in indices]
    K = [add(z[i], shift[i]) for i in indices]
    a, b, l, m = K
    R = [a, add(a, neg(b)), neg(add(l, m)), m]
    for i in indices:
        require(inside(K[i], X[i]) and inside(R[i], X[i]), "contraction or symmetry")
    radius = min(min(-lo, hi) for lo, hi in B)
    ratio = max(max(map(abs, t)) for t in shift) / radius
    return K, norm, ratio


def real(q):
    return arb(fmpq(str(q)))


def catalogue(j, K, values):
    x, y, T, Tstar = map(Q, values)
    H = 3*(x*x+y*y) - Q(5, 2)
    lo, hi = rat(j["H"])
    require(lo <= H <= hi < 0, "energy mismatch")
    a, b, l, m = [real(v).union(real(w)) for v, w in K]
    require(a > b and b > 0, "section chart")
    # At the fixed point of the reversor, b = a/2 and m = -2l.
    n = ((real(H) - 3*l*l + 5/a) * 4/3).sqrt()
    scale = 2/a
    period = box(j["period"])
    err = [l / scale.sqrt() - real(x), n / (2 * scale.sqrt()) - real(y),
           period*scale*scale.sqrt()-real(T), period*real(-H)*real(-H).sqrt()-real(Tstar)]
    require(all(t.is_finite() for t in err), "nonfinite catalogue comparison")
    return [t.abs_upper() for t in err]


def verify(path):
    ctx.prec = 352
    j = json.loads(path.read_text())
    values = json.loads((Path(__file__).parent / "rows.json").read_text())["33"]
    require(j["row"] == 33 and j["prec"] == 288 and j["N"] == 42, "wrong case")
    require(0 < Q(j["max_link"]) <= Q(j["width"]), "local boxes")
    require(0 < Q(j["time_tail_max"]) < Q("1e-48"), "local time tail")
    require(Q(j["min_distance_fixed_chain"]) > 0, "collision")
    events = [rat(pair) for pair in j["crossings"]]
    require(len(events) == 102 and events[0][0] > 0 and events[-1] == rat(j["period"])
            and all(b < c for (_, b), (c, _) in zip(events, events[1:])), "event list")
    K, norm, ratio = krawczyk(j)
    print("rational contraction norm, displacement / radius", real(norm).str(10),
          real(ratio).str(10))
    distances = catalogue(j, K, values)
    print("upper bounds on normalized errors vx, vy, T, T*", *(e.str(10) for e in distances))
    require(all(e < arb("1e-45") for e in distances), "catalogue identification")
    s, angles, gap, signs, D, det = polar.twist(polar.read_jet(j))
    print("trace roots", s)
    print("rotation numbers", angles)
    print("minimum angle gap lower bound", gap)
    print("Krein signs", signs)
    print("polarized twist", D)
    print("polarized det", det)
    require(signs == [1, 1] and gap > arb("0.00199") and det < 0, "wrong branch")

    # Independent eigensolver and formal monomial substitution.
    from kam.normalform_arb import read_jet, torsion
    ctx.prec = 288
    other = torsion(read_jet(path), require_twist=True)
    require(other["sigma"] == signs and other["detD"].overlaps(det), "disagreement")
    require(all(other["D"][i][k].overlaps(D[i][k]) for i in range(2) for k in range(2)),
            "twist entry disagreement")
    require(Q(j["min_distance_fixed_chain"]) > Q(52,100), "separation bound")
    require(norm < Q(10)**(-28) and ratio < Q(10)**(-4), "contraction bounds")
    for x, bounds in zip(s, [(1999843111122, 1999843111126, 1000000000000), (-1674017867458, -1674017867454, 1000000000000)]):
        a,b,scale = bounds
        require(x*scale > a and x*scale < b, "trace-root bound")
    for x in (det, other["detD"]):
        a,b,scale = (-3005318509560, -3005318509554, 100000)
        require(x*scale > a and x*scale < b, "determinant bound")
    print("substitution det", other["detD"])
    print("PASS HS.33 fixed-point and nondegeneracy tests on supplied jet")


if __name__ == "__main__":
    verify(Path(sys.argv[1]))
