"""Exact signed-STAR band certificates with optional distinguished slots."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations_with_replacement, product

from conditional import check_polar, polygon
from pairs import binverse, plus, polynomials, required_cells, variable_times
from slope import check_row_box

ONE = (1, 0, 0, 0)
X = (0, 1, 0, 0)
LOW, HIGH = F(437, 4500), F(563, 4500)
SLOT_NAMES = {
    "all": ("ordinary",),
    "L": ("ordinary", "outlier"),
    "H": ("ordinary", "outlier"),
    "L-coincident": ("ordinary", "both"),
    "H-coincident": ("ordinary", "both"),
    "L-distinct": ("ordinary", "minimum", "outlier"),
    "H-distinct": ("ordinary", "minimum", "outlier"),
}


def verify_profile(data):
    v, ml, mh = map(F, (data["v"], data["ml"], data["mh"]))
    assert 0 < v < 1 and 0 < ml <= mh <= 1
    scope = data.get("scope", "all")
    slots = SLOT_NAMES[scope]
    if scope != "all":
        assert v == F(143, 200)
    weights, traces = [list(map(F, data[k])) for k in ("P", "S")]
    assert weights[0] == 0 and weights[-1] == F(1, 3)
    assert 0 < traces[0] <= ml and traces[-1] >= (3 / (1 - v) - 2) * mh
    assert all(a < b for seq in (weights, traces) for a, b in zip(seq, seq[1:]))
    if "coincident" in scope or "distinct" in scope:
        assert ml < mh and ml in traces and mh in traces
    if scope.startswith("L"):
        assert LOW in weights
    if scope.startswith("H"):
        assert HIGH in weights

    alpha = (1 - v) / 3
    beta = (1 - F(81649, 100000)) / 2
    assert (1 - 2 * beta)**2 < F(2, 3)
    mu, nu, charge, retention = map(F, data["multipliers"])
    assert min(charge, retention) >= 0
    offsets = {slot: F(data["offsets"][slot]) for slot in slots}
    assert offsets["ordinary"] + mu <= 0
    assert (10 - len(slots)) * offsets["ordinary"] + sum(offsets[s] for s in slots[1:]) == 0
    raw, same, bx, by, U, V = polynomials(v)
    inv3, inv2 = binverse(3), binverse(2)
    scale = data["scale"]
    assert isinstance(scale, int) and scale > 0
    tables = {
        slot: {tuple(node): tuple(F(k, scale) for k in row)
               for node, row in zip(table["nodes"], table["values"], strict=True)}
        for slot, table in data["tables"].items()
    }
    assert set(tables) == set(slots)
    assert all(len(row) == 7 and row[4] >= 0 and row[5] >= 0 and row[6] >= 0
               and row[4] + row[5] >= retention
               for table in tables.values() for row in table.values())
    pinched = data.get("pinched", False)
    switched = data.get("switched", False)
    normal = data.get("normal", False)
    assert isinstance(normal, bool)
    if normal:
        from pinching import face_list, vertices as polygon_vertices
    assert isinstance(pinched, bool) and isinstance(switched, bool)
    assert not switched or pinched
    if pinched:
        from pinching import pinched_gain

    def applicable(slot, i, j):
        if slot in ("outlier", "both"):
            if scope.startswith("L") and weights[i+1] > LOW:
                return False
            if scope.startswith("H") and weights[i] < HIGH:
                return False
        if slot in ("minimum", "both"):
            return ml <= traces[j] <= traces[j+1] <= mh
        return True

    cells = {slot: [(i, j) for i, j in required_cells(v, ml, weights, traces)
                    if applicable(slot, i, j)]
             for slot in slots}
    active = {}
    for slot in slots:
        table = tables[slot]
        active[slot] = {}
        for i, j in cells[slot]:
            vertices = [table[i + a, j + b] for a, b in product(range(2), repeat=2)]
            drops = [max(F(0), table[ii, j][4] - table[ii, j + 1][4])
                     for ii in (i, i + 1)]
            p0, p1 = weights[i:i+2]
            s0, s1 = traces[j:j+2]
            for a, b in product(range(2), repeat=2):
                active[slot].setdefault((i + a, j + b), []).append((p0, s0, s1))

            def sample(a, b):
                x, y = F(a, 3), F(b, 2)
                p, s = (1 - x) * p0 + x * p1, (1 - y) * s0 + y * s1
                mix = ((1-x)*(1-y), (1-x)*y, x*(1-y), x*y)
                A, B, C, D, lam, rho, theta = (
                    sum(k * row[g] for k, row in zip(mix, vertices, strict=True)) for g in range(7))
                bound = (raw - v) * s + 3 * v * same * s * p * p
                bound += 3 * (A * (1 - p) + B * (F(1, 3) - p) + C / 3 + D * (1 - p * s))
                bound += lam * (alpha * s - (F(1, 2) - alpha) * mh)
                bound += charge * (2 * alpha - v * mh / 3) - nu * (s - 1)
                bound += retention * ml / 6 - rho * ((1 - 2 * alpha) * mh - alpha * s) / 2
                bound += theta * alpha * s
                curvature = (s1 - s0) * y * (1-y) * ((1-x)*drops[0] + x*drops[1]) / 4
                return p * (bound - curvature - F(1, 10**12)) - mu * (1-9*p) - offsets[slot]

            samples = [[sample(a, b) for b in range(3)] for a in range(4)]
            controls = [[sum(inv3[i0][a] * inv2[j0][b] * samples[a][b]
                             for a, b in product(range(4), range(3)))
                         for j0 in range(3)] for i0 in range(4)]
            if not check_row_box(controls, p0, p1, s0, s1, v, ml):
                raise ArithmeticError(f"row {slot} {(i, j)} fails physical Bernstein check")


    @lru_cache(maxsize=8192)
    def at(slot, cell, p, s):
        i, j = cell
        x = (p - weights[i]) / (weights[i+1] - weights[i])
        y = (s - traces[j]) / (traces[j+1] - traces[j])
        corners = [tables[slot][i+a, j+b] for a, b in product(range(2), repeat=2)]
        mix = ((1-x)*(1-y), (1-x)*y, x*(1-y), x*y)
        return p, s, tuple(sum(k*value for k, value in zip(mix, value_set, strict=True))
                           for value_set in zip(*corners, strict=True))

    count = 0

    def pair(left, right, domain):
        nonlocal count
        pl, sl, sh, ul, tl, th = domain
        c1 = 1 - 2 * alpha - alpha * tl / sh
        c2 = 1 - 2 * alpha - alpha * sl / th
        if min(c1, c2) < 0 or pl*sl + ul*tl + (1-pl-ul)*ml > 1:
            return
        xmax = min(F(1), (1-3*pl)*(1-3*ul)/(9*pl*ul)) if pl and ul else F(1)
        p, s, (A, B, C, D, la, _, theta_i) = left
        u, t, (E, G, H, J, lb, _, theta_j) = right
        good = alpha * (la*t + lb*s) / 2 + (alpha-beta) * (theta_i*t + theta_j*s)
        base = plus((s*u+t*p, U), (s*p+t*u, V), (-A-E-D*t-J*s+good, ONE), (-B-G-good, X))
        one = plus((s*u, by), (-s*p, bx), (-C+theta_j*s*beta, ONE),
                   (-theta_j*s*(1-beta), X))
        two = plus((t*p, by), (-t*u, bx), (-H+theta_i*t*beta, ONE),
                   (-theta_i*t*(1-beta), X))
        cp = charge + (la+lb) / 2
        def polar_test(points):
            nonlocal count
            for y, z, bounds in points:
                poly = plus((1, base), (y[0], one), (y[1], variable_times(one)),
                            (z[0], two), (z[1], variable_times(two)))
                cost = tuple(cp * (s * ya + t * za) for ya, za in zip(y, z, strict=True))
                if not check_polar(poly, cost, bounds):
                    raise ArithmeticError(f"overlap {bounds}; directed costs {y}, {z}")
                count += 1

        if normal:
            delta_i = 2 * alpha - (1-alpha) * th / sl
            delta_j = 2 * alpha - (1-alpha) * sh / tl
            normal_faces = []
            if delta_i > 0:
                normal_faces.append((-1,tl/sh,-delta_i,delta_i))
            if delta_j > 0:
                normal_faces.append((sl/th,-1,-delta_j,delta_j))
            if normal_faces:
                cuts = face_list(c1,c2,sl/th,tl/sh,v) + normal_faces
                try:
                    polar_test(polygon_vertices(cuts,(F(0),xmax)))
                except ArithmeticError:
                    if not pinched:
                        raise
                else:
                    return
        if pinched:
            count += pinched_gain(base, one, two, cp, s, t, (sl,sh,tl,th),
                                  c1,c2,v,xmax, None,
                                  (alpha,beta,theta_i,theta_j) if switched else None)
            return
        polar_test(polygon(c1, c2, sl/th, tl/sh, v, xmax))

    def incident(slot, node):
        i, j = node
        return sorted(set(cells[slot]).intersection(product((i-1,i), (j-1,j))))

    def box(cell):
        i, j = cell
        return tuple(weights[i:i+2]), tuple(traces[j:j+2])

    local = data.get("local", False)
    assert isinstance(local, bool)
    for slot, other in combinations_with_replacement(slots, 2):
        if slot == other and slot != "ordinary":
            continue
        left, right = active[slot], active[other]
        edges = (combinations_with_replacement(sorted(left), 2) if slot == other
                 else product(sorted(left), sorted(right)))
        successful = set()
        deferred = set()
        for n, m in edges:
            i, a = n
            j, b = m
            pl, sl, sh = tuple(f(z) for f, z in zip((min, min, max), zip(*left[n])))
            ul, tl, th = tuple(f(z) for f, z in zip((min, min, max), zip(*right[m])))
            try:
                pair((weights[i], traces[a], tables[slot][n]),
                     (weights[j], traces[b], tables[other][m]), (pl,sl,sh,ul,tl,th))
            except ArithmeticError as error:
                if not local:
                    raise ArithmeticError(f"pair {slot} {n}, {other} {m}: {error}") from error
                deferred.update(product(incident(slot,n), incident(other,m)))
            else:
                successful.add((n, m))
        weight_index = {p: i for i, p in enumerate(weights)}
        trace_index = {s: j for j, s in enumerate(traces)}

        def cover(c, d, limits, depth=0):
            (pl, _), (sl, sh), (ul, _), (tl, th) = limits
            for p, s, u, t in product(*limits):
                n = weight_index.get(p), trace_index.get(s)
                m = weight_index.get(u), trace_index.get(t)
                key = tuple(sorted((n,m))) if slot == other and None not in (*n,*m) else (n,m)
                if key in successful:
                    continue
                try:
                    pair(at(slot,c,p,s), at(other,d,u,t), (pl,sl,sh,ul,tl,th))
                except ArithmeticError as error:
                    if depth == 8:
                        raise ArithmeticError(f"local pair {slot} {c}, {other} {d}, box {limits}: {error}") from error
                    axis = (1,3,0,2)[depth % 4]
                    a, b = limits[axis]
                    middle = (a+b)/2
                    cover(c,d,limits[:axis]+((a,middle),)+limits[axis+1:],depth+1)
                    cover(c,d,limits[:axis]+((middle,b),)+limits[axis+1:],depth+1)
                    return

        for c, d in sorted(deferred):
            cover(c, d, box(c)+box(d))
    print("Verified signed-STAR band", v, ml, mh, scope, sum(map(len, cells.values())),
          "cells and", count, "pair vertices", flush=True)
    return v, ml, mh, scope
