# (c) 2026 Vlad-Andrei Pomirleanu
"""Observation metrics and geometric initial conditions. All inputs are unlabeled."""

import numpy as np
from scipy.linalg import eigh, solve, solveh_banded
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import eigsh
from scipy.spatial.distance import cdist

RADIUS = 11.543765698667173
TWIST = 0.4537589640535134
PHASE = 1.23690148101011
HEIGHT = -7.095760346157815
PITCH = 2.8


def screw(length,shape=()):
    r,t,phase,height,pitch = shape or (RADIUS,TWIST,PHASE,HEIGHT,PITCH)
    q = np.arange(length)
    def curve(theta,h):
        return np.stack((r*np.cos(q*t+theta),r*np.sin(q*t+theta),pitch*q+h),1)
    return np.stack((curve(0,0),curve(phase,height)),1)


def proper(template, anchors):
    x = template - template.mean(0)
    y = anchors - anchors.mean(0)
    u, _, v = np.linalg.svd(x.T @ y)
    if np.linalg.det(u @ v) < 0:
        u[:, -1] *= -1
    return x @ u @ v + anchors.mean(0)


def polarity(x):
    j = np.argmax(abs(x), 0)
    return x * np.where(x[j, np.arange(x.shape[1])] < 0, -1.0, 1.0)


def metric_seed(d):
    n = len(d)
    m = -0.5 * d * d
    m -= m.mean(0)
    m -= m.mean(1, keepdims=True)
    w, q = eigh(m, subset_by_index=(n - 3, n - 1), check_finite=False)
    return polarity(q[:, ::-1]) * np.sqrt(np.maximum(w[::-1], 1.0e-4))


def spectral_columns(n,s):
    """Normalized invariants of the ten measured eigenvalues."""
    x=(s-.09)*10./n-1.
    z=x-x.mean()
    c=np.full_like(x,x.mean())
    h=np.full_like(x,n/(n+208.))
    r=np.linspace(-1.,1.,10,dtype=x.dtype)
    return np.stack((np.ones_like(s),x,h*x,c,h*c,h,r,r*h,z*z,(z*z)*h,x*x,x*x*h),-1)


def observation_metric(modes,rule=()):
    n = len(modes)
    z = modes.reshape(n, -1).astype(float) / 2
    s, q = eigh(z @ z.T, subset_by_index=(n - 10, n - 1))
    # Pool the projected covariance with its isotropic ten-dimensional mean.
    h = n / (n + 208.0)
    if rule:
        eigenvalues=(1.+spectral_columns(n,s)@np.asarray(rule))*n/10.
    else:
        eigenvalues=(1.-h)*(s-.09)+h*n/10.
    scale = np.sqrt(np.maximum(eigenvalues, 1.0e-5))
    y = 2.5 * np.sqrt(10) * q * scale
    y -= y.mean(0)
    radius = np.linalg.norm(y, axis=1, keepdims=True)
    starts = []
    for power in (0.0, 2.0 / 3.0, 4.0 / 3.0, 2.0):
        # Angular whitening varies the spectral seed without using labels.
        _, v = eigh(y.T @ (y / np.maximum(radius, 1.0e-10) ** power))
        a = polarity(y @ v[:, -3:][:, ::-1])
        if power > 0:
            a *= radius / np.maximum(np.linalg.norm(a, axis=1, keepdims=True), 1.0e-10)
        starts.append(a - a.mean(0))
    # Add oblique rank-three sections of the same ten-dimensional metric.
    rng=np.random.default_rng(907)
    for k in range(8):
        scale=np.linspace(.45,1.35,10)**(k%4)
        basis=np.linalg.qr(scale[:,None]*rng.normal(size=(10,3)))[0]
        a=y@basis
        a*=radius/np.maximum(np.linalg.norm(a,axis=1,keepdims=True),1.e-10)
        starts.append(a-a.mean(0))
    return cdist(y, y), np.stack(starts)


def prepare_stress(prior,starts,cfg):
    """Advance the observed metric with a fixed momentum before the fitted steps."""
    if cfg.stress_start==0:
        return starts
    x = np.ascontiguousarray(starts,"f")
    d = np.ascontiguousarray(prior,"f")
    m = np.zeros_like(x)
    for _ in range(cfg.stress_start):
        r = (x*x).sum(-1,keepdims=True)
        squared = r+r.swapaxes(-1,-2)-2.*(x@x.swapaxes(-1,-2))
        a = d/np.sqrt(np.maximum(squared,1.e-6))
        nxt = (a.sum(-1,keepdims=True)*x-a@x)/len(d)
        m = cfg.stress_momentum*m + (nxt-x)
        x = x+m
    if len(x)>4:
        squared=(x*x).sum(-1,keepdims=True)
        dist=np.sqrt(np.maximum(squared+squared.swapaxes(1,2)-2.*(x@x.swapaxes(1,2)),0.))
        val=((dist-d)**2).mean((1,2))
        chosen=[]
        for k in np.argsort(val,kind="stable"):
            if not chosen or all(np.linalg.norm(dist[k]-dist[j])>.001*np.linalg.norm(d) for j in chosen):
                chosen.append(k)
            if len(chosen)==4:break
        if len(chosen)<4: chosen.extend(k for k in np.argsort(val) if k not in chosen)
        x=x[chosen[:4]]
    return x


def covariance(x, links, bridges, tension=2.4, ridge=0.02, pull=0.15):
    """Apply the centered covariance of a chain with local elastic corrections."""
    from scipy.sparse.linalg import LinearOperator, splu

    n = len(x)
    w = 1.0 + (tension - 1.0) * x[:-1, 13].astype(float) * x[1:, 13]
    diag = np.r_[w, 0.0] + np.r_[0.0, w] + ridge
    free = diags((-w, diag, -w), (-1, 0, 1), format="csc")
    constrained = free.copy()
    for edges, adjust in ((links, pull), (bridges, 5.0 * pull)):
        if not len(edges):
            continue
        i, j = np.array(sorted(edges)).T
        u = np.ones(len(i)) * adjust
        rows = np.r_[i, j, i, j]
        cols = np.r_[i, j, j, i]
        constrained += coo_matrix((np.r_[u, u, -u, -u], (rows, cols)), shape=(n, n)).tocsc()
    factor = splu(constrained, permc_spec="MMD_AT_PLUS_A")

    def apply(vec):
        v = vec.reshape(n, -1)
        z = free @ factor.solve(v, trans="T")
        z -= z.mean(0)
        flow = np.cumsum(z[::-1], axis=0)[::-1]
        r = np.vstack((np.zeros_like(z[:1]), np.cumsum(flow[1:] / w[:, None], axis=0)))
        r -= r.mean(0)
        return factor.solve(free @ r).reshape(vec.shape)

    return LinearOperator((n, n), dtype=np.float64, matvec=apply, matmat=apply)


def elastic_seed(x, links, bridges, power=0.625, rule=3):
    n = len(x)
    v0 = np.sin(0.716 * np.arange(n))
    w, q = eigsh(covariance(x, links, bridges), k=3, which="LA", v0=v0, tol=1.0e-10)
    raw = polarity(q[:, ::-1]) * np.maximum(w[::-1], 1.0e-12) ** power
    scale = 0.89 * np.sqrt(n * (16 + 0.22 * n))
    if rule == 3:
        # Three coefficients fitted to training radii after optimal registration.
        scale = np.sqrt(n) * np.exp(
            1.400867766055028
            + 0.3059882250225682 * np.log(w.sum() / n)
            - 0.07271516156501405 * np.log(n / 128.0)
        )
    return raw * (scale / np.linalg.norm(raw))


def chain_metric(x, path, i, j, link, bridge):
    gap = np.abs(i - j)
    value = np.minimum(1.48 * path**0.681, 12.5 + 0.2 * np.sqrt(path))
    # Maximal runs of the observed span indicator.
    runs = np.cumsum(np.r_[0, np.diff(x[:, 13]) != 0])
    same = (runs[i] == runs[j]) & (x[i, 13] > 0.5)
    helix = np.hypot(1.6 * np.sin(np.deg2rad(50.0) * gap), 0.8647 * gap)
    near = same & (gap <= 4)
    d = np.where(near, helix, np.where(same, 0.80 * gap + 0.58, value))
    d = np.where(bridge, 2.55, np.where(link, 3.0, d))
    return np.where(gap == 1, 1.5, d), near


def ribbon_metric(v, path, gap, asymmetric=True):
    n = len(path)
    delta = gap - 1.0
    arc = 5.9 * gap / np.sqrt(1 + 0.092 * delta + (delta / 6.25) ** 2)
    remote = 8.55 * np.sqrt(path + 1.0)
    blend = np.clip((gap - 4.0) / 13, 0, 0.72)
    prior = arc + blend * (remote - arc)
    strength = np.zeros_like(prior)
    for row in v.graph.stacks:
        a, b = row.T
        prior[a, b] = prior[b, a] = 15.15
        strength[a, b] = strength[b, a] = 1.0
        for change, d in ((1, 13.25), (-1, 17.80)):
            live = (b + change >= 0) & (b + change < n) & (np.abs(b + change - a) > 1)
            i, j = a[live], b[live] + change
            prior[i, j] = prior[j, i] = d if asymmetric else 15.525
            strength[i, j] = strength[j, i] = 0.66
    prior = np.where(gap == 1, 5.9, prior)
    np.fill_diagonal(prior, 0.0)
    return prior, strength


def fit_stacks(z, stacks, shape=()):
    out = z.copy()
    for row in stacks:
        ids = row.reshape(-1)
        if len(ids) >= 4:
            out[ids] = proper(screw(len(row),shape).reshape(-1, 3), z[ids])
    return out


def project_metric(d, bond, local, stacks=None, rounds=10, minimum=3.6, seed=None, shape=()):
    """Majorization on the initial metric, followed by proper body alignment."""
    n = len(d)
    y = metric_seed(d) if seed is None else seed.copy()
    w = (0.6 / n) / (1 + (d / (minimum * 3)) ** 2) + 0.55 * local + 2.0 * bond
    np.fill_diagonal(w, 0)
    system = np.diag(w.sum(1) + 0.35) - w
    t = solve(system, np.eye(n), assume_a="pos")
    for _ in range(rounds):
        if stacks:
            y = fit_stacks(y,stacks,shape)
        r = np.maximum(cdist(y, y), 0.01)
        a = w * (d / r - 1) + 0.12 * np.maximum(minimum / r - 1, 0) * (~bond)
        np.fill_diagonal(a, 0)
        reaction = a.sum(1)[:, None] * y - a @ y
        y += t @ reaction
        y -= y.mean(0)
    return fit_stacks(y,stacks,shape) if stacks else y


def preconditioner(n, chain, couplings, lam, mu):
    """Store the band inverse and the two factors of its Woodbury correction."""
    diag = np.ones(n) + lam * (np.r_[0.0, chain] + np.r_[chain, 0.0])
    off = -lam * chain.astype(float)
    band = np.stack((diag, np.r_[off, 0.0]))

    def base(rhs):
        return solveh_banded(band, rhs, lower=True, check_finite=False)

    u = np.zeros((n, max(1, len(couplings))))
    for idx, (i, j) in enumerate(couplings):
        u[i, idx] = np.sqrt(mu)
        u[j, idx] = -np.sqrt(mu)
    z = base(u)
    c = solve(np.eye(u.shape[1]) + u.T @ z, z.T, assume_a="pos")
    b = base(np.eye(n)) if n <= 512 else np.empty((0, 0))
    return tuple(np.ascontiguousarray(a, np.float32) for a in (b, z, c, diag, off))


def graph_metric(x, path, bond):
    """Covalent radii, local angle constraints and deterministic symmetry breaking."""
    n = len(x)
    types = x[:, :5].argmax(1)
    degree = bond.sum(1)
    radii = np.array([0.317, 0.765, 0.708, 0.655, 0.566])[types]
    d = radii[:, None] + radii[None, :] + 0.87 * (path - 1)
    # Infer the mean observed edge weight within each adjacent type class.
    mult = bond.astype(float) @ x[:, :5]
    strength = 4.0 * x[:, 10:15] / np.maximum(mult, 1)
    order = strength[:, types]
    correction = 0.166 * np.clip(0.5 * (order + order.T) - 1.0, 0.0, 1.7)
    d -= correction * bond
    np.fill_diagonal(d, 0.0)
    for i in range(n):
        sites = np.flatnonzero(bond[i])
        ct = -1 / 3
        if degree[i] == 3 and types[i] == 1:
            ct = -0.5
        if degree[i] == 2 and types[i] == 1:
            ct = -0.995
        for t, j in enumerate(sites):
            for k in sites[:t]:
                if not bond[j, k]:
                    a, b = d[i, j], d[i, k]
                    d[j, k] = d[k, j] = np.sqrt(a * a + b * b - 2 * ct * a * b)
    local = np.where(bond, 1.0, np.where(path == 2, 0.32, 0.0))
    # Resolve repeated eigenvalues with a small deterministic diagonal perturbation.
    m = -0.5 * d * d
    m -= m.mean(0)
    m -= m.mean(1, keepdims=True)
    s = np.arange(n)[:, None] + 1.0
    m += np.diag(s[:, 0] * 1.0e-4)
    w, q = eigh(m, subset_by_index=(n - 3, n - 1))
    y = polarity(q) * np.sqrt(np.maximum(w, 0.01))
    y += 0.13 * np.sin(s * np.array([[1.146, 2.38, 4.157]]))
    weight = 2.7 * local + 0.028
    np.fill_diagonal(weight, 0)
    inv = solve(np.diag(weight.sum(1) + 0.14) - weight, np.eye(n), assume_a="pos")
    for step in range(24):
        r = np.maximum(cdist(y, y), 0.01)
        a = weight * (d / r - 1.0) + 0.32 * np.maximum(1.34 / r - 1, 0) * (~bond)
        np.fill_diagonal(a, 0)
        y += 1.13 * inv @ (a.sum(1)[:, None] * y - a @ y)
    return d, local, y - y.mean(0)
