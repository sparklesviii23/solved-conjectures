"""Exact / high-precision re-check of a slice side (plane z = 0).
Coordinates are converted to exact rationals (Fraction of the float value, or given rationals).
Hull facets are verified exactly; side membership uses exact signs (no snapping); crossing points
are exact rationals; angles, development, apex and margins are evaluated with mpmath at DPS digits.
Usage: exact_side(X, side) -> dict(tau, margin, margin2, winding_ok, visible)"""
from fractions import Fraction as F
import itertools
import numpy as np
import mpmath as mp
from scipy.spatial import ConvexHull

mp.mp.dps = 60


def _sub(a, b): return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]
def _cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def _dot(a, b): return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def exact_hull(Xf):
    """brute-force exact hull (all triples), for small point sets; raises on coplanar facets"""
    X = [[F(c) for c in p] for p in Xf]
    n = len(X)
    cen = [sum(p[i] for p in X) / n for i in range(3)]
    tris = []
    for a_, b_, c_ in itertools.combinations(range(n), 3):
        a, b, c = X[a_], X[b_], X[c_]
        nr = _cross(_sub(b, a), _sub(c, a))
        if nr == [0, 0, 0]:
            continue
        vals = [_dot(nr, _sub(X[j], a)) for j in range(n)]
        pos = any(v > 0 for v in vals); neg = any(v < 0 for v in vals)
        if pos and neg:
            continue
        if sum(1 for v in vals if v == 0) > 3:
            raise ValueError('coplanar points on a facet: degenerate')
        s = [a_, b_, c_]
        if pos:  # make outward
            s = [a_, c_, b_]
        tris.append(s)
    return X, tris


def mpv(p): return [mp.mpf(c.numerator) / c.denominator for c in p]
def mpang(u, w):
    cr = _cross(u, w)
    return mp.atan2(mp.sqrt(_dot(cr, cr)), _dot(u, w))


def exact_side(Xf, side=+1):
    X, tris = exact_hull(Xf)
    z = [p[2] * side for p in X]
    # crossing structure: corners keyed by vertex or edge
    segs = []
    for t in tris:
        keys = []
        for k in range(3):
            i, j = t[k], t[(k + 1) % 3]
            if z[i] == 0: keys.append(('v', i))
            if z[i] * z[j] < 0: keys.append(('e',) + tuple(sorted((i, j))))
        keys = list(dict.fromkeys(keys))
        if len(keys) == 2:
            if keys[0][0] == 'v' and keys[1][0] == 'v':
                third = [z[x] for x in t if z[x] != 0]
                if not third or third[0] < 0:
                    continue
            segs.append((keys[0], keys[1], t))
        elif len(keys) > 2:
            raise ValueError('face in plane')
    adj = {}
    for a, b, t in segs:
        adj.setdefault(a, []).append((b, t)); adj.setdefault(b, []).append((a, t))
    assert all(len(v) == 2 for v in adj.values()), 'slice not a simple cycle'
    start = segs[0][0]; cyc = [start]; prev = None; cur = start; segtri = []
    while True:
        nx = [x for x in adj[cur] if x[0] != prev] if prev is not None else [adj[cur][0]]
        nxt, t = nx[0]; segtri.append(t)
        prev, cur = cur, nxt
        if cur == start: break
        cyc.append(cur)
    def pt(key):
        if key[0] == 'v': return X[key[1]]
        i, j = key[1], key[2]
        tt = z[i] / (z[i] - z[j])
        return [X[i][c] + tt * (X[j][c] - X[i][c]) for c in range(3)]
    P = [pt(k) for k in cyc]
    # orientation: side on the left w.r.t. outward normal
    t0 = segtri[0]
    a, b, c = (X[i] for i in t0)
    nr = _cross(_sub(b, a), _sub(c, a))
    left = _cross(nr, _sub(P[1], P[0]))
    if left[2] * side < 0:
        cyc = cyc[::-1]; P = P[::-1]
    m = len(P)
    # angles on the side (z*side >= 0), wedge by wedge, in mpmath
    nvec = [0, 0, side]
    def wedge(pp, a_dir, w_vec, gamma):
        # length of {t in [0,gamma]: n.(cos t a + sin t aperp) >= 0}
        a_ = a_dir; wv = w_vec
        proj = _dot(wv, a_)
        ap = [wv[i] - proj * a_[i] for i in range(3)]
        nap = mp.sqrt(_dot(ap, ap)); ap = [x / nap for x in ap]
        A_, B_ = _dot(nvec, a_), _dot(nvec, ap)
        t0_ = mp.atan2(B_, A_)
        tot = mp.mpf(0)
        for kk in (-2, -1, 0, 1, 2):
            lo, hi = t0_ - mp.pi / 2 + 2 * mp.pi * kk, t0_ + mp.pi / 2 + 2 * mp.pi * kk
            L_, H_ = max(lo, 0), min(hi, gamma)
            if H_ > L_: tot += H_ - L_
        return tot
    alph = []
    for key, p in zip(cyc, P):
        pm = mpv(p); tot = mp.mpf(0)
        if key[0] == 'v':
            vi = key[1]
            for t in tris:
                if vi in t:
                    k = t.index(vi)
                    q, r = mpv(X[t[(k + 1) % 3]]), mpv(X[t[(k + 2) % 3]])
                    u = _sub(q, pm); nu = mp.sqrt(_dot(u, u)); u = [x / nu for x in u]
                    w = _sub(r, pm)
                    tot += wedge(pm, u, w, mpang(u, w))
        else:
            i, j = key[1], key[2]
            e = _sub(mpv(X[j]), mpv(X[i])); ne = mp.sqrt(_dot(e, e)); e = [x / ne for x in e]
            for t in tris:
                if i in t and j in t:
                    third = [x for x in t if x not in (i, j)][0]
                    tot += wedge(pm, e, _sub(mpv(X[third]), pm), mp.pi)
        alph.append(tot)
    L = []
    for k in range(m):
        d = _sub(P[(k + 1) % m], P[k])
        L.append(mp.sqrt(mp.mpf(_dot(d, d).numerator) / _dot(d, d).denominator))
    # development
    D = [mp.mpc(0)]; h = mp.mpf(0)
    for i in range(m):
        D.append(D[-1] + L[i] * mp.expj(h)); h += mp.pi - alph[(i + 1) % m]
    tau = h
    zrot = mp.expj(tau)
    A = (D[m] - zrot * D[0]) / (1 - zrot)
    sg = 1 if tau > 0 else -1
    marg = []; marg2 = []; dphi = mp.mpf(0)
    for i in range(m):
        E = D[i + 1] - D[i]; P0 = D[i] - A; P1 = D[i + 1] - A
        cr0 = mp.im(mp.conj(E) * (-P0)) / (abs(E) * abs(P0))
        cr1 = mp.im(mp.conj(E) * (-P1)) / (abs(E) * abs(P1))
        marg.append(min(sg * cr0, sg * cr1))
        tt = min(max(mp.re(mp.conj(E) * (-P0)) / abs(E) ** 2, 0), 1)
        marg2.append(sg * mp.im(mp.conj(E) * (-P0)) / abs(E) / abs(P0 + tt * E))
        dphi += mp.arg(P1 / P0)
    wind = abs(dphi - tau) < mp.mpf(10) ** (-30)
    return dict(tau=tau, margin=min(marg), margin2=min(marg2), winding_ok=wind, dphi=dphi,
                visible=wind and min(marg) > 0, ncorners=m, alphas=alph, lengths=L, apex=A, keys=cyc)


def cone_from_data(L, alph):
    """mpmath development + apex + margins from side lengths and side angles"""
    m = len(L)
    D = [mp.mpc(0)]; h = mp.mpf(0)
    for i in range(m):
        D.append(D[-1] + L[i] * mp.expj(h)); h += mp.pi - alph[(i + 1) % m]
    tau = h
    if abs(tau) < mp.mpf(10) ** (-40):
        raise ValueError('cylinder case not handled in exact checker')
    zrot = mp.expj(tau)
    A = (D[m] - zrot * D[0]) / (1 - zrot)
    sg = 1 if tau > 0 else -1
    marg = []; marg2 = []; dphi = mp.mpf(0)
    for i in range(m):
        E = D[i + 1] - D[i]; P0 = D[i] - A; P1 = D[i + 1] - A
        marg.append(min(sg * mp.im(mp.conj(E) * (-P0)) / (abs(E) * abs(P0)),
                        sg * mp.im(mp.conj(E) * (-P1)) / (abs(E) * abs(P1))))
        tt = min(max(mp.re(mp.conj(E) * (-P0)) / abs(E) ** 2, 0), 1)
        marg2.append(sg * mp.im(mp.conj(E) * (-P0)) / abs(E) / abs(P0 + tt * E))
        dphi += mp.arg(P1 / P0)
    wind = abs(dphi - tau) < mp.mpf(10) ** (-30)
    return dict(tau=tau, margin=min(marg), margin2=min(marg2), winding_ok=wind, dphi=dphi,
                visible=wind and min(marg) > 0, ncorners=m, apex=A)


def exact_face(Q2, U3):
    """exact face-side check: R = conv(Q x {0} u U), Q in z=0 (exact rationals), U strictly above.
    Facets found exactly (coplanar facets grouped as polygons).  Side angle at each vertex c of Q
    = sum over non-Q facets through c of the facet-polygon angle at c (pi if c is interior to a
    facet edge)."""
    import math
    Qr = [[F(a), F(b), F(0)] for a, b in Q2]
    Ur = [[F(c) for c in p] for p in U3]
    assert all(p[2] > 0 for p in Ur)
    X = Qr + Ur; n = len(X); nq = len(Qr)
    facets = {}
    for a_, b_, c_ in itertools.combinations(range(n), 3):
        a, b, c = X[a_], X[b_], X[c_]
        nr = _cross(_sub(b, a), _sub(c, a))
        if nr == [0, 0, 0]:
            continue
        vals = [_dot(nr, _sub(X[j], a)) for j in range(n)]
        if any(v > 0 for v in vals) and any(v < 0 for v in vals):
            continue
        on = frozenset(j for j in range(n) if vals[j] == 0)
        if all(X[j][2] == 0 for j in on):
            continue  # the face Q
        facets[on] = nr
    qset = set()
    alph_d = {}
    for on, nr in facets.items():
        idx = sorted(on)
        # order the facet's points around their centroid in the facet plane (float), then keep
        # extreme points; Q points that are not polygon vertices lie on an edge -> angle pi
        cen = [sum(float(X[j][t]) for j in idx) / len(idx) for t in range(3)]
        nrf = np.array([float(x) for x in nr]); nrf /= np.linalg.norm(nrf)
        e1 = np.array([float(x) for x in _sub(X[idx[0]], X[idx[1]])]); e1 /= np.linalg.norm(e1)
        e2 = np.cross(nrf, e1)
        ang = {j: math.atan2(np.dot(np.array([float(x) for x in X[j]]) - cen, e2),
                             np.dot(np.array([float(x) for x in X[j]]) - cen, e1)) for j in idx}
        order = sorted(idx, key=lambda j: ang[j])
        k = len(order)
        for pos, j in enumerate(order):
            if j >= nq:
                continue
            qset.add(j)
            pv, nx = order[pos - 1], order[(pos + 1) % k]
            # exact collinearity of pv, j, nx -> j interior to an edge: angle pi
            cr = _cross(_sub(X[pv], X[j]), _sub(X[nx], X[j]))
            if cr == [0, 0, 0]:
                a_here = mp.pi
            else:
                a_here = mpang(_sub(mpv(X[pv]), mpv(X[j])), _sub(mpv(X[nx]), mpv(X[j])))
            alph_d[j] = alph_d.get(j, mp.mpf(0)) + a_here
    qv = sorted(qset)
    cx = sum(float(X[i][0]) for i in qv) / len(qv); cy = sum(float(X[i][1]) for i in qv) / len(qv)
    qv.sort(key=lambda i: math.atan2(float(X[i][1]) - cy, float(X[i][0]) - cx))
    alph = [alph_d[i] for i in qv]
    m = len(qv)
    L = []
    for k in range(m):
        d = _sub(X[qv[(k + 1) % m]], X[qv[k]]); dd = _dot(d, d)
        L.append(mp.sqrt(mp.mpf(dd.numerator) / dd.denominator))
    r = cone_from_data(L, alph)
    r['alphas'] = alph; r['lengths'] = L
    return r
