#!/usr/bin/env python3
"""Decide whether a closed polygonal curve on a convex polyhedron lives on a cone
to its left (O'Rourke-Vilcu, arXiv:1102.0823), and test slice curves.

Input of the decision procedure (cone_check):
  lengths[i] = length of the edge from corner c_i to c_{i+1} (indices mod n)
  turns[i]   = left turn tau_i = pi - L(c_i) at corner c_i, L = left surface angle
Only the left neighbourhood enters, so this is all the data needed.

Algorithm (see literature.md, "Criterion"):
  1. Develop the curve from c_0: X_0 = 0, heading 0, X_{k+1} = X_k + l_k e^{i h_k},
     h_k = tau_1 + ... + tau_k.  The holonomy of the flat left collar is the rigid
     motion M(z) = e^{i tau} z + X_n with tau = sum tau_i = 2pi - Omega_L.
  2. Candidate cone (unique, Lemma 3 + Gauss-Bonnet on the cone):
       0 < tau < 2pi : apex a = fixed point of M on the left side, cone angle tau;
      -2pi < tau < 0 : apex a = fixed point of M on the right side, cone angle |tau|,
                       left collar on the unbounded side (Theorem 2 situation);
       tau = 0       : cylinder of period v = X_n (must be nonzero);
       tau = +-2pi   : plane (M = identity), developed polygon must be simple.
  3. Lift: phi_k = continuous argument of X_k - a.  Necessary: the development avoids a
     and the total argument change equals tau exactly (not only mod 2pi).
  4. Lives on the cone  <=>  (3) and the periodic lift is injective, i.e. no segment
     s_i meets M^k(s_j) at a point with equal lifted argument (k in Z, trivial
     adjacencies excluded).
  5. Visible from the apex  <=>  every edge has signed angular increment of sign(tau)
     (strictly).  Visibility implies (4).
"""
import cmath
import math
import sys

import numpy as np

TOL = 1e-9


def signed_angle(u, v):
    return math.atan2((u.conjugate() * v).imag, (u.conjugate() * v).real)


def develop(lengths, turns):
    n = len(lengths)
    X = [0j]
    h = 0.0
    for k in range(n):
        if k > 0:
            h += turns[k]
        X.append(X[-1] + lengths[k] * cmath.exp(1j * h))
    tau = float(sum(turns))
    return X, tau


def seg_intersect(p1, p2, q1, q2):
    """Proper or touching intersection point of segments p1p2 and q1q2, or None."""
    d1 = p2 - p1
    d2 = q2 - q1
    den = (d1.conjugate() * d2).imag
    w = q1 - p1
    if abs(den) < 1e-14:
        return None  # parallel; collinear overlaps are reported by neighbours
    s = (w.conjugate() * d2).imag / den
    t = (w.conjugate() * d1).imag / den
    if -TOL <= s <= 1 + TOL and -TOL <= t <= 1 + TOL:
        return p1 + s * d1
    return None


def cone_check(lengths, turns):
    n = len(lengths)
    X, tau = develop(lengths, turns)
    out = {"n": n, "tau": tau, "Omega_side": 2 * math.pi - tau}
    if abs(tau) < 1e-12:
        v = X[n]
        out["type"] = "cylinder"
        if abs(v) < 1e-12:
            out.update(lives=False, visible=False, reason="holonomy identity with zero turn")
            return out
        e = v / abs(v)
        proj = [(x / e).real for x in X]  # coordinate along the period
        incr = [proj[k + 1] - proj[k] for k in range(n)]
        out["visible"] = all(d > TOL for d in incr)
        # simplicity on the cylinder: segments vs translates by k v
        W = max(proj) - min(proj)
        K = int(W / abs(v)) + 1
        bad = None
        for i in range(n):
            for j in range(n):
                for k in range(-K, K + 1):
                    if k == 0 and abs(i - j) <= 1:
                        continue
                    if (k == 1 and i == n - 1 and j == 0) or (k == -1 and i == 0 and j == n - 1):
                        continue
                    if seg_intersect(X[i], X[i + 1], X[j] + k * v, X[j + 1] + k * v) is not None:
                        bad = (i, j, k)
                        break
                if bad:
                    break
            if bad:
                break
        out["simple_on_cone"] = bad is None
        out["lives"] = bad is None
        out["witness"] = bad
        return out
    if abs(abs(tau) - 2 * math.pi) < 1e-12:
        out["type"] = "plane"
        # closed planar polygon must be simple, orientation sign(tau)
        closed = abs(X[n]) < 1e-9
        bad = None
        for i in range(n):
            for j in range(i + 2, n):
                if i == 0 and j == n - 1:
                    continue
                if seg_intersect(X[i], X[i + 1], X[j], X[j + 1]) is not None:
                    bad = (i, j, 0)
        out.update(lives=closed and bad is None, visible=None, witness=bad)
        return out
    rot = cmath.exp(1j * tau)
    a = X[n] / (1 - rot)  # fixed point of M(z) = rot*z + X_n
    out["type"] = "cone, apex on this side" if tau > 0 else "cone, apex on other side"
    out["cone_angle"] = abs(tau)
    out["apex"] = a
    if min(abs(x - a) for x in X) < 1e-12:
        out.update(lives=False, visible=False, reason="development hits apex")
        return out
    incr = []
    for k in range(n):
        u, w = X[k] - a, X[k + 1] - a
        # segment through the apex?
        cr = (u.conjugate() * w).imag
        if abs(cr) < 1e-14 and (u.conjugate() * w).real < 0:
            out.update(lives=False, visible=False, reason="edge passes through apex")
            return out
        incr.append(signed_angle(u, w))
    phi = [0.0]
    for d in incr:
        phi.append(phi[-1] + d)
    out["dphi"] = phi[-1]
    out["winding_ok"] = abs(phi[-1] - tau) < 1e-7
    sgn = 1 if tau > 0 else -1
    out["visible"] = out["winding_ok"] and all(sgn * d > TOL for d in incr)
    if not out["winding_ok"]:
        out.update(lives=False, simple_on_cone=False, reason="argument change != tau")
        return out
    # simplicity of the periodic lift
    W = max(phi) - min(phi)
    K = int(W / abs(tau)) + 1
    Mk = lambda z, k: rot ** k * (z - a) + a

    def lifted(p, start, phistart):
        return phistart + signed_angle(start - a, p - a)

    bad = None
    for i in range(n):
        for j in range(n):
            for k in range(-K, K + 1):
                if k == 0 and (i == j or abs(i - j) == 1):
                    continue
                if (k == 1 and i == n - 1 and j == 0) or (k == -1 and i == 0 and j == n - 1):
                    continue
                if k == 0 and {i, j} == {0, n - 1}:
                    # c_0 = X_0 and X_n are different lifts; real intersection only if lifts agree
                    pass
                q1, q2 = Mk(X[j], k), Mk(X[j + 1], k)
                p = seg_intersect(X[i], X[i + 1], q1, q2)
                if p is None:
                    continue
                f1 = lifted(p, X[i], phi[i])
                f2 = lifted(p, q1, phi[j] + k * tau)
                if abs(f1 - f2) < 1e-7:
                    bad = (i, j, k)
                    break
            if bad:
                break
        if bad:
            break
    out["simple_on_cone"] = bad is None
    out["lives"] = bad is None
    out["witness"] = bad
    return out


# ---------------------------------------------------------------- slice curves

def polytope(points):
    from scipy.spatial import ConvexHull
    hull = ConvexHull(points)
    P = hull.points
    tris = []
    for simp, eq in zip(hull.simplices, hull.equations):
        a, b, c = simp
        nrm = np.cross(P[b] - P[a], P[c] - P[a])
        if np.dot(nrm, eq[:3]) < 0:
            b, c = c, b
        tris.append((a, b, c))
    return P, tris, hull.vertices


def curvatures(P, tris, nv):
    ang = np.zeros(len(P))
    for t in tris:
        for k in range(3):
            o, u, w = t[k], t[(k + 1) % 3], t[(k + 2) % 3]
            e1, e2 = P[u] - P[o], P[w] - P[o]
            ang[o] += math.acos(np.clip(np.dot(e1, e2) / np.linalg.norm(e1) / np.linalg.norm(e2), -1, 1))
    om = np.zeros(len(P))
    for v in nv:
        om[v] = 2 * math.pi - ang[v]
    return om


def vec_angle(x, y):
    return math.acos(np.clip(np.dot(x, y) / np.linalg.norm(x) / np.linalg.norm(y), -1, 1))


def slice_curve(P, tris, nv, nrm, d):
    """Generic slice (plane avoids vertices). Returns lengths, up-side turns,
    Omega_up, Omega_down, corners."""
    s = P @ nrm - d
    if min(abs(s[v]) for v in nv) < 1e-9:
        return None
    edge_faces = {}
    for fi, t in enumerate(tris):
        for k in range(3):
            u, w = t[k], t[(k + 1) % 3]
            if s[u] * s[w] < 0:
                edge_faces.setdefault(frozenset((u, w)), []).append(fi)
    if not edge_faces:
        return None
    # each crossed face has two crossed edges
    face_edges = {}
    for e, fs in edge_faces.items():
        for f in fs:
            face_edges.setdefault(f, []).append(e)
    e0 = next(iter(edge_faces))
    cyc_e, cyc_f = [e0], []
    f = edge_faces[e0][0]
    e = e0
    while True:
        cyc_f.append(f)
        e2 = [x for x in face_edges[f] if x != e][0]
        if e2 == e0:
            break
        cyc_e.append(e2)
        f = [x for x in edge_faces[e2] if x != f][0]
        e = e2
    # corners: crossing points; corner i on edge cyc_e[i]; segment i in face cyc_f[i]
    def cross_pt(e):
        u, w = tuple(e)
        return P[u] + (P[w] - P[u]) * (s[u] / (s[u] - s[w]))

    C = [cross_pt(e) for e in cyc_e]
    n = len(C)
    # orientation: up side (s>0) on the left of segment 0 (in face cyc_f[0])
    t0 = tris[cyc_f[0]]
    fn = np.cross(P[t0[1]] - P[t0[0]], P[t0[2]] - P[t0[0]])
    if np.dot(np.cross(fn, C[1] - C[0]), nrm) < 0:
        C = C[::-1]
        cyc_e = cyc_e[::-1]
    lengths, turns = [], []
    for i in range(n):
        c, cp, cn = C[i], C[i - 1], C[(i + 1) % n]
        u, w = tuple(cyc_e[i])
        up = u if s[u] > 0 else w
        theta_up = vec_angle(cp - c, P[up] - c) + vec_angle(P[up] - c, cn - c)
        turns.append(math.pi - theta_up)
        lengths.append(float(np.linalg.norm(cn - c)))
    om = curvatures(P, tris, nv)
    Om_up = sum(om[v] for v in nv if s[v] > 0)
    Om_dn = sum(om[v] for v in nv if s[v] < 0)
    return dict(lengths=lengths, turns=turns, Omega_up=Om_up, Omega_down=Om_dn, corners=C)


def tetra_test():
    h = math.sqrt(2 / 3)
    pts = np.array([[1, 0, 0], [-0.5, math.sqrt(3) / 2, 0], [-0.5, -math.sqrt(3) / 2, 0], [0, 0, h]]) * 1.0
    P, tris, nv = polytope(pts)
    sl = slice_curve(P, tris, nv, np.array([0, 0, 1.0]), 2 * h / 3)
    return sl, cone_check(sl["lengths"], sl["turns"])


def random_trials(N=200, npts=12, seed=1):
    rng = np.random.default_rng(seed)
    stats = {"total": 0, "lives": 0, "visible": 0, "fail": []}
    for trial in range(N):
        pts = rng.normal(size=(npts, 3))
        P, tris, nv = polytope(pts)
        nrm = rng.normal(size=3)
        nrm /= np.linalg.norm(nrm)
        proj = P[nv] @ nrm
        d = rng.uniform(proj.min(), proj.max())
        sl = slice_curve(P, tris, nv, nrm, d)
        if sl is None:
            continue
        r = cone_check(sl["lengths"], sl["turns"])
        assert abs(r["Omega_side"] - sl["Omega_up"]) < 1e-7, (r["Omega_side"], sl["Omega_up"])
        stats["total"] += 1
        stats["lives"] += bool(r["lives"])
        stats["visible"] += bool(r.get("visible"))
        if not r["lives"] or not r.get("visible"):
            stats["fail"].append((trial, r.get("type"), r.get("lives"), r.get("visible"), r.get("reason"), r.get("witness")))
    return stats


if __name__ == "__main__":
    sl, r = tetra_test()
    print("tetra 2/3 slice:", {k: r[k] for k in ("tau", "type", "lives", "visible")})
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
    st = random_trials(N)
    print({k: st[k] for k in ("total", "lives", "visible")})
    for f in st["fail"][:20]:
        print("non-visible/failing:", f)
