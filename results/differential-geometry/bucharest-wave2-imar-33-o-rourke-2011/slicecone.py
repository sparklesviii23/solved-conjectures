"""Slice curves of convex polyhedra and the cone test of O'Rourke-Vilcu (arXiv:1102.0823).

A closed polygonal curve C on a polyhedral surface, together with a vertex-free strip N on one
side, is a flat annulus.  Orient C with N on its left.  The left angles alpha_i at the corners
and the edge lengths l_i determine the development of the strip; going once around C gives a
holonomy  z -> A + e^{i tau}(z - A),  tau = sum (pi - alpha_i)  (= 2pi - Omega_side by
Gauss-Bonnet).  The unique candidate cone (Lemma 3) has angle |tau| and apex the fixed point A.
C lives on that cone with the apex enclosed iff the developed curve winds once around A with
total polar-angle change exactly tau and is simple on the cone; it is *visible* from the apex
iff in addition the polar angle is strictly monotone along C (every generator meets C once).

margin = min over developed edges and their endpoints of  sign(tau) * sin(angle(edge, A - pt));
visibility <=> margin > 0 and total polar change == tau.
"""
import numpy as np
from scipy.spatial import ConvexHull

TWO_PI = 2 * np.pi


# ---------------------------------------------------------------- polyhedron + slice
class Poly:
    def __init__(self, pts):
        pts = np.asarray(pts, float)
        h = ConvexHull(pts)
        self.V = pts
        used = np.unique(h.simplices)
        # outward-oriented triangles
        tris = []
        c = pts[used].mean(0)
        for s in h.simplices:
            a, b, d = pts[s]
            nrm = np.cross(b - a, d - a)
            if np.dot(nrm, a - c) < 0:
                s = s[[0, 2, 1]]
            tris.append(s)
        self.T = np.array(tris)
        self.used = used
        self.normals = []
        for s in self.T:
            a, b, d = pts[s]
            nrm = np.cross(b - a, d - a)
            self.normals.append(nrm / np.linalg.norm(nrm))
        self.normals = np.array(self.normals)

    def curvature(self):
        """angle deficit at each hull vertex"""
        ang = {}
        for s in self.T:
            for k in range(3):
                p, q, r = self.V[s[k]], self.V[s[(k + 1) % 3]], self.V[s[(k + 2) % 3]]
                u, w = q - p, r - p
                a = np.arctan2(np.linalg.norm(np.cross(u, w)), np.dot(u, w))
                ang[s[k]] = ang.get(s[k], 0.0) + a
        return {k: TWO_PI - v for k, v in ang.items()}


def _wedge_halfspace_angle(a, aperp, gamma, n):
    """length of {t in [0,gamma] : n.(cos t a + sin t aperp) >= 0}"""
    A, B = np.dot(n, a), np.dot(n, aperp)
    # f(t) = A cos t + B sin t ; sample-free exact: roots of f on [0, gamma]
    R = np.hypot(A, B)
    if R < 1e-15:
        return gamma  # wedge lies in the plane: count fully (degenerate)
    t0 = np.arctan2(B, A)  # f = R cos(t - t0); f>=0 iff |t - t0| <= pi/2 (mod 2pi)
    # intersect [0,gamma] with union over k of [t0 - pi/2 + 2pi k, t0 + pi/2 + 2pi k]
    tot = 0.0
    for k in (-2, -1, 0, 1, 2):
        lo, hi = t0 - np.pi / 2 + TWO_PI * k, t0 + np.pi / 2 + TWO_PI * k
        L, H = max(lo, 0.0), min(hi, gamma)
        if H > L:
            tot += H - L
    return tot


def slice_curve(P, n, d, eps=1e-11):
    """Return corners (m x 3), lists of incidence for each corner, as a cycle oriented so the
    side n.x > d is on the LEFT (outward normal convention).  Returns None if degenerate."""
    n = np.asarray(n, float)
    n = n / np.linalg.norm(n)
    s = P.V @ n - d
    s = np.where(np.abs(s) < eps, 0.0, s)
    segs = []  # each: (pt1, key1, pt2, key2, tri index)
    def key_vertex(i):
        return ('v', int(i))
    def key_edge(i, j):
        i, j = sorted((int(i), int(j)))
        return ('e', i, j)
    def pt_of(key):
        if key[0] == 'v':
            return P.V[key[1]]
        i, j = key[1], key[2]
        t = s[i] / (s[i] - s[j])
        return P.V[i] + t * (P.V[j] - P.V[i])
    for ti, tri in enumerate(P.T):
        ss = s[tri]
        if np.all(ss == 0):
            return None  # face in plane
        keys = []
        for k in range(3):
            i, j = tri[k], tri[(k + 1) % 3]
            if ss[k] == 0:
                keys.append(key_vertex(i))
            if ss[k] * ss[(k + 1) % 3] < 0:
                keys.append(key_edge(i, j))
        keys = list(dict.fromkeys(keys))
        if len(keys) == 2:
            # if both are vertices, the segment is a triangle edge lying in plane: it belongs to
            # two triangles; keep it once (from the triangle on the positive side)
            if keys[0][0] == 'v' and keys[1][0] == 'v':
                third = [x for x in ss if x != 0]
                if not third or third[0] < 0:
                    continue
            segs.append((keys[0], keys[1], ti))
        elif len(keys) > 2:
            return None
    if len(segs) < 3:
        return None
    # chain
    adj = {}
    for a, b, ti in segs:
        adj.setdefault(a, []).append((b, ti))
        adj.setdefault(b, []).append((a, ti))
    if any(len(v) != 2 for v in adj.values()):
        return None
    start = segs[0][0]
    cyc = [start]
    tris = []
    prev = None
    cur = start
    while True:
        nxts = adj[cur]
        cand = [x for x in nxts if x[0] != prev] if prev is not None else [nxts[0]]
        if prev is not None and len(cand) == 0:
            return None
        nxt, ti = cand[0] if prev is None else cand[0]
        if prev is not None and nxts[0][0] == prev and nxts[1][0] == prev:
            return None
        tris.append(ti)
        prev, cur = cur, nxt
        if cur == start:
            break
        cyc.append(cur)
        if len(cyc) > len(segs) + 2:
            return None
    pts = np.array([pt_of(k) for k in cyc])
    # orientation: positive side on the left: left = N x t must have positive n-component
    t = pts[1] - pts[0]
    N = P.normals[tris[0]]
    if np.dot(np.cross(N, t), n) < 0:
        cyc = cyc[::-1]
        pts = pts[::-1]
    return dict(keys=cyc, pts=pts, s=s, n=n, d=d)


def side_angles(P, sl, side=+1):
    """angle at each corner on the side sign(n.x-d)==side, measured on the surface."""
    n = sl['n'] * side
    s = sl['s']
    out = []
    for key, p in zip(sl['keys'], sl['pts']):
        tot = 0.0
        if key[0] == 'v':
            vi = key[1]
            for tri in P.T:
                if vi in tri:
                    k = list(tri).index(vi)
                    q, r = P.V[tri[(k + 1) % 3]], P.V[tri[(k + 2) % 3]]
                    a = (q - p) / np.linalg.norm(q - p)
                    w = r - p
                    gamma = np.arctan2(np.linalg.norm(np.cross(a, w)), np.dot(a, w))
                    ap = w - np.dot(w, a) * a
                    ap /= np.linalg.norm(ap)
                    tot += _wedge_halfspace_angle(a, ap, gamma, n)
        else:
            i, j = key[1], key[2]
            a = P.V[j] - P.V[i]
            a /= np.linalg.norm(a)
            for tri in P.T:
                if i in tri and j in tri:
                    third = [x for x in tri if x != i and x != j][0]
                    w = P.V[third] - p
                    ap = w - np.dot(w, a) * a
                    ap /= np.linalg.norm(ap)
                    tot += _wedge_halfspace_angle(a, ap, np.pi, n)
        out.append(tot)
    return np.array(out)


def total_angles(P, sl):
    """total surface angle at each corner (2pi minus curvature)"""
    curv = P.curvature()
    return np.array([TWO_PI - curv[k[1]] if k[0] == 'v' else TWO_PI for k in sl['keys']])


# ---------------------------------------------------------------- development / cone test
def develop(lengths, alphas):
    """lengths[i] = |c_i c_{i+1}|, alphas[i] = left angle at c_i.  Returns D (m+1 complex), tau."""
    m = len(lengths)
    D = np.zeros(m + 1, complex)
    h = 0.0
    for i in range(m):
        D[i + 1] = D[i] + lengths[i] * np.exp(1j * h)
        h += np.pi - alphas[(i + 1) % m]
    return D, h  # h = tau (turn at c_0 included as last)


def cone_test(lengths, alphas, tol=1e-9):
    """returns dict(tau, cone_angle, apex, margin, winding_ok, visible, dphi)"""
    D, tau = develop(lengths, alphas)
    m = len(lengths)
    E = D[1:] - D[:-1]
    El = np.abs(E)
    res = dict(tau=tau, cone_angle=abs(tau), D=D)
    if abs(tau) > 1e-12:
        z = np.exp(1j * tau)
        A = (D[m] - z * D[0]) / (1 - z)
        res['apex'] = A
        sg = np.sign(tau)
        P0, P1 = D[:-1] - A, D[1:] - A
        cr0 = np.imag(np.conj(E) * (-P0)) / (El * np.abs(P0))
        cr1 = np.imag(np.conj(E) * (-P1)) / (El * np.abs(P1))
        marg = sg * np.minimum(cr0, cr1) if sg > 0 else np.minimum(sg * cr0, sg * cr1)
        dphi = np.angle(P1 / P0)
        tot = dphi.sum()
        res['dphi'] = tot
        res['winding_ok'] = abs(tot - tau) < 1e-6
        res['edge_margin'] = marg
        res['margin'] = marg.min() if res['winding_ok'] else -1.0 - abs(tot - tau)
        # margin2: signed distance apex->edge line over distance apex->segment (scale free;
        # equals the sine at the segment point nearest the apex; same sign as margin)
        t = np.clip(np.real(np.conj(E) * (-P0)) / El**2, 0, 1)
        near = np.abs(P0 + t * E)
        sd = sg * np.imag(np.conj(E) * (-P0)) / El
        m2 = sd / near
        res['edge_margin2'] = m2
        res['margin2'] = m2.min() if res['winding_ok'] else -1.0 - abs(tot - tau)
    else:
        T = D[m] - D[0]
        res['apex'] = None
        if abs(T) < 1e-12:
            res.update(margin=-9.0, margin2=-9.0, winding_ok=False, dphi=0.0)
            return res
        That = T / abs(T)
        dots = np.real(np.conj(E) * That) / El
        res['edge_margin'] = dots
        res['winding_ok'] = True
        res['dphi'] = 0.0
        res['margin'] = dots.min()
        res['margin2'] = dots.min()
    res['visible'] = res['margin'] > tol
    return res


def embedding_test(lengths, alphas, samples=40):
    """Weaker test: is the developed curve simple on the cone (winding once, correct side)?
    Lift to (log r, phi~) on the universal cover; check the closed curve modulo the deck
    translation phi~ -> phi~ + tau for self-intersections (polyline approximation)."""
    D, tau = develop(lengths, alphas)
    m = len(lengths)
    if abs(tau) < 1e-12:
        T = D[m] - D[0]
        That = T / abs(T)
        pts = []
        for i in range(m):
            for t in np.linspace(0, 1, samples, endpoint=False):
                z = D[i] + t * (D[i + 1] - D[i])
                pts.append((np.real(np.conj(z) * That), np.imag(np.conj(z) * That)))
        X = np.array(pts)
        period = abs(T)
        coordper = 0
    else:
        z = np.exp(1j * tau)
        A = (D[m] - z * D[0]) / (1 - z)
        pts = []
        phi = np.angle(D[0] - A)
        for i in range(m):
            for t in np.linspace(0, 1, samples, endpoint=False):
                w = D[i] + t * (D[i + 1] - D[i]) - A
                if pts:
                    phi += np.angle(w / prev)
                pts.append((phi, np.log(abs(w))))
                prev = w
        w = D[m] - A
        phi += np.angle(w / prev)
        X = np.array(pts)
        if abs(phi - np.angle(D[0] - A) - tau) > 1e-6:
            return False, 'winding %.6f vs tau %.6f' % (phi - np.angle(D[0] - A), tau)
        period = tau
        coordper = 0
    # closed polyline with shift by period in coordinate 0; check segments vs shifted copies
    Y = np.vstack([X, X[:1] + np.array([period, 0]) * (1 if coordper == 0 else 0)])
    segs = [(Y[k], Y[k + 1]) for k in range(len(Y) - 1)]
    nS = len(segs)
    a = np.array([s[0] for s in segs]); b = np.array([s[1] for s in segs])
    for shift in (-2, -1, 0, 1, 2):
        off = np.array([shift * period, 0.0])
        for i in range(nS):
            p, q = a[i], b[i]
            c, dd = a + off, b + off
            # vectorized segment intersection
            def cr(u, v):
                return u[..., 0] * v[..., 1] - u[..., 1] * v[..., 0]
            r = q - p
            sv = dd - c
            den = cr(r, sv)
            with np.errstate(divide='ignore', invalid='ignore'):
                t = cr(c - p, sv) / den
                u = cr(c - p, r) / den
            hit = (np.abs(den) > 1e-14) & (t > 1e-9) & (t < 1 - 1e-9) & (u > 1e-9) & (u < 1 - 1e-9)
            if shift == 0:
                idx = np.arange(nS)
                hit &= (np.abs(idx - i) > 1) & ~((i == 0) & (idx == nS - 1)) & ~((i == nS - 1) & (idx == 0))
            if hit.any():
                return False, 'self-intersection on cone (shift %d)' % shift
    return True, 'simple'


def analyse_slice(P, n, d, eps=1e-11):
    sl = slice_curve(P, n, d, eps=eps)
    if sl is None:
        return None
    pts = sl['pts']
    m = len(pts)
    L = np.linalg.norm(np.roll(pts, -1, 0) - pts, axis=1)
    out = dict(sl=sl, lengths=L)
    tot = total_angles(P, sl)
    for side in (+1, -1):
        al = side_angles(P, sl, side)
        if side == -1:
            # reverse orientation so the negative side is on the left
            Ls = L[::-1][np.r_[1:m, 0]] if False else np.roll(L[::-1], -1)
            als = al[::-1]
            # corners reversed: c'_k = c_{m-1-k}; edge'_k = c'_k c'_{k+1} = edge_{m-2-k}
            Ls = np.array([L[(m - 2 - k) % m] for k in range(m)])
        else:
            Ls, als = L, al
        r = cone_test(Ls, als)
        r['alphas'] = als
        r['lengths'] = Ls
        out[side] = r
    out['total'] = tot
    return out


def classify(alphas, other, eps=1e-9):
    """paper's classes for a side with angles alphas, other-side angles other"""
    conv = np.all(alphas <= np.pi + eps)
    refl = np.all(alphas >= np.pi - eps)
    bad = np.sum(alphas < np.pi - eps)
    other_conv = np.all(other <= np.pi + eps)
    if conv:
        return 'convex'
    if refl:
        return 'reflex'
    if bad == 1 and other_conv:
        return 'reflexloop-otherconvex'
    return 'open'
