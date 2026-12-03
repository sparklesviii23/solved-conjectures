"""Arsenal certificate rows for the qutrit kernel-contact game.  All numbers are float.

Rows are indexed by ordered (k, i, j), i, j != k, i == j allowed, with probability
c_k c_i c_j / (3 m^2), m = 3 - c_k.  Groups use the pair-merged key tuple(sorted(set(t))).
Costs are normalised to S = sum_u c_u tr(Y_u) = 1.

Column conventions (LP row:  sum_c x_c col_c + loss <= 0, minimise x_tau):
  kind 'tau'  : -cond_j, multiplier tau >= 0
  kind 'free' : zero expectation, multiplier free
  kind 'pos'  : nonnegative expectation on surviving tuples, multiplier >= 0
  kind 'loss' : last two columns, Core-6 and G1 Gurvits losses.
A column has inA = True when it is affine or concave in Y (Master A).
"""
import itertools
from functools import lru_cache
import torch as T

T.set_default_dtype(T.float64)

MCUT = 651 / 10000                 # certified: 1953/10000 at S = 3 (verify_qutrit_075.pyz)
COST = 43253 / 4759518             # certified all-axis pinching gate at S = 1 (verify_075_direct.pyz)
BARY = 43253 / 14278554            # Ybar >= BARY * I (Gate 0)
UT = 7846024 / 2379759             # s_u <= UT (Gate 0)
ANISO = 77 / 2423                  # mean anisotropy gate at S = 1 (verify_075_direct.pyz)
CMAX = 992831 / 10**6              # max weight gate (verify_075_direct.pyz)
KERNELS = ((0, 1), (1, 0), (0, 2), (1, 1), (2, 0), (2, 2), (3, 0))


def trace(A): return A.diagonal(dim1=-2, dim2=-1).sum(-1).real
def outer(x): return x[..., :, None] * x[..., None, :].conj()
def dot(x, y): return (x.conj() * y).sum(-1)
def root(x): return x.clamp_min(0).sqrt()
def qf(v, H): return (v.conj().unsqueeze(-2) @ H @ v.unsqueeze(-1))[..., 0, 0].real
def mv(H, v): return (H @ v.unsqueeze(-1)).squeeze(-1)


def jacobi(l, m, x):
    from math import comb
    return sum(comb(l, k) * comb(l + m, l - k) * ((x - 1) / 2) ** (l - k) * ((x + 1) / 2) ** k for k in range(l + 1))


def sqrt_rank2(B, Q, det):
    d = root(det)
    return (B + d[..., None, None] * Q) / root(trace(B) + 2 * d).clamp_min(1e-18)[..., None, None]


@lru_cache(None)
def indices(n, device):
    rows = [(k, i, j) for k in range(n) for i in range(n) for j in range(n) if i != k and j != k]
    keys = sorted(set(tuple(sorted(set(t))) for t in rows), key=lambda t: (len(t), t))
    gid = {t: a for a, t in enumerate(keys)}
    triples = list(itertools.combinations(range(n), 3))
    tpos = {t: a for a, t in enumerate(triples)}
    L = lambda a: T.tensor(a, dtype=T.long, device=device)
    return dict(rows=L(rows), groups=L([gid[tuple(sorted(set(t)))] for t in rows]), keys=keys,
                triples=L(triples), tpos=L([tpos.get(tuple(sorted(t)), 0) for t in rows]),
                distinct=T.tensor([len(set(t)) == 3 for t in rows], device=device))


def geometry(c, R, Y, S=None, Ybar=None):
    """Per-tuple quantities shared by rows, gates and the exact oracle.
    S / Ybar overrides evaluate rows of a local (augmented) tuple with global S and barycenter."""
    I3 = T.eye(3, dtype=R.dtype, device=R.device)
    g = {}
    g['P'] = P = outer(R); g['Q'] = Q = I3 - P
    Aip = T.einsum('bkp,bjp->bkj', R.conj(), R)                    # <r_k|r_j>
    g['h'] = h = Aip.abs(); g['x'] = (h * h).clamp(0, 1)
    gauge = T.where(h > 1e-14, Aip.conj() / h.clamp_min(1e-300), T.ones_like(Aip))
    phi = R[:, None, :, :] * gauge[..., None] - h[..., None] * R[:, :, None, :]
    g['phi'] = phi
    g['t'] = t = (phi.abs() ** 2).sum(-1)
    tn = root(t)
    g['phihat'] = T.where(tn[..., None] > 1e-9, phi / tn.clamp_min(1e-300)[..., None], T.zeros_like(phi))
    g['s'] = s = trace(Y)
    g['S'] = S = (c * s).sum(-1) if S is None else S
    g['a'] = a = T.einsum('bjp,bipq,bjq->bij', R.conj(), Y, R).real        # a[i,j] = <r_j|Y_i|r_j>
    g['q'] = q = a.transpose(1, 2)                                          # q[k,i] = <r_k|Y_i|r_k>
    g['p'] = s[:, None, :] - q                                              # p[k,i] = tr(Q_k Y_i)
    g['Ybar'] = Ybar = (c[:, :, None, None].to(Y.dtype) * Y).sum(1) / 3 if Ybar is None else Ybar
    g['B'] = Q[:, :, None] @ Y[:, None] @ Q[:, :, None]                     # B[k,i] = Q_k Y_i Q_k
    diff = Y[:, None] - Y[:, :, None]                                       # [u,v] = Y_v - Y_u
    g['Lpair'] = Lp = T.linalg.eigvalsh(diff)[..., 0]
    g['DP'] = s[:, :, None] + Lp - (2 * s[:, :, None] + s[:, None, :]) / 12
    g['baa'] = 5 / 6 * s[:, :, None] - a - s[:, None, :] / 12
    g['ybr'] = ybr = qf(R, Ybar[:, None])                                   # <r_u|Ybar|r_u>
    g['Lbar'] = Lb = T.linalg.eigvalsh(Ybar[:, None] - Y)[..., 0]
    g['DPbar'] = s + Lb - (2 * s + S[:, None] / 3) / 12
    g['utbar'] = 5 / 18 * S[:, None] - ybr - s / 12
    a1, b1, x = a, q, g['x']                                                # a1=a[k,j], b1=q[k,j]
    rad = root(t * (a1 + b1) ** 2 + x * (a1 - b1) ** 2)
    g['Copt'] = T.where(t > 1e-12, (a1 + b1 - rad) / (2 * t.clamp_min(1e-12)), T.zeros_like(t))
    return g


def b2_gate(c, g):
    """E_j[beta^B2(k,i,j)] for every (k,i) (i over all labels).  Counterexample => > 0."""
    s, t, Copt, p = g['s'], g['t'], g['Copt'], g['p']
    tail = (c[:, None, :] / 2 * t * (Copt - s[:, None, :] / 12)).sum(-1)    # [k]
    return p / 2 - (s[:, :, None] + s[:, None, :]) / 12 + tail[:, :, None]


def jmin(c, R, Y, iters=12, extra=48, seed=0, axis=False):
    """Float search for min_u J_Y(u); returns an upper bound on the true minimum (and its axis)."""
    b, n = c.shape
    gen = T.Generator(device=c.device).manual_seed(seed)
    ev = T.linalg.eigh(Y)[1]
    rnd = T.randn((b, extra, 3), generator=gen, device=c.device, dtype=R.real.dtype) \
        + 1j * T.randn((b, extra, 3), generator=gen, device=c.device, dtype=R.real.dtype)
    cand = T.cat([R, ev[..., 0], ev[..., 2], rnd], 1)
    cand = cand / cand.norm(dim=-1, keepdim=True)
    P = outer(R)

    def J(u):
        ov = (T.einsum('bcp,blp->bcl', u.conj(), R).abs() ** 2)
        yl = T.einsum('bcp,blpq,bcq->bcl', u.conj(), Y, u).real
        return (c[:, None, :] * ov * yl).sum(-1), ov, yl
    val0 = J(cand)[0]
    best, arg = val0.min(1)
    bestu = cand[T.arange(b), arg]
    u = cand
    for _ in range(iters):
        val, ov, yl = J(u)
        M = (c[:, None, :, None, None] * (ov[..., None, None] * Y[:, None] + yl[..., None, None] * P[:, None])).sum(2)
        u = T.linalg.eigh(M)[1][..., 0]
        v, a = J(u)[0].min(1)
        better = v < best
        bestu = T.where(better[:, None], u[T.arange(b), a], bestu)
        best = T.minimum(best, v)
    return (best, bestu) if axis else best


def gates(c, R, Y, g=None, jsearch=True):
    if g is None: g = geometry(c, R, Y)
    n = c.shape[1]
    eye = T.eye(n, dtype=T.bool, device=c.device)
    out = {}
    out['cmax'] = c.amax(-1)
    out['DPmin'] = g['DP'].masked_fill(eye, 1e9).amin((-1, -2))
    out['smin'] = g['s'].amin(-1)
    out['smax'] = g['s'].amax(-1)
    out['B2min'] = b2_gate(c, g).amin((-1, -2))
    out['aniso'] = (c * root(2 * trace(Y @ Y) - g['s'] ** 2)).sum(-1)
    out['J'] = jmin(c, R, Y) if jsearch else T.full_like(out['cmax'], 1e9)
    S = g['S']
    base = (out['cmax'] < CMAX) & (out['DPmin'] > 0) & (out['smin'] > MCUT * S) & (out['smax'] < UT * S) \
        & (out['B2min'] > 0) & (out['J'] > COST * S)
    out['survA'] = base
    out['survB'] = base & (out['aniso'] > ANISO * S)
    return out


def losses(R, Y, g, triples):
    X = R[:, triples].transpose(-1, -2)
    u, sv, vh = T.linalg.svd(X, full_matrices=False)
    W = u @ vh
    Z = W.mH[:, :, None] @ Y[:, triples] @ W[:, :, None]
    B = g['B']
    giv, anchor = [], []
    for hh in range(3):
        v, w = (hh + 1) % 3, (hh + 2) % 3
        M = Z[:, :, v] - Z[:, :, w]
        gap = root((M[:, :, v, v].real - M[:, :, w, w].real) ** 2 + 4 * M[:, :, v, w].abs() ** 2)
        giv.append(Z[:, :, hh, hh, hh].real + (Z[:, :, v, v, v].real + Z[:, :, v, w, w].real
                                                 + Z[:, :, w, v, v].real + Z[:, :, w, w, w].real - gap) / 2)
        A1 = B[:, triples[:, hh], triples[:, v]]
        A2 = B[:, triples[:, hh], triples[:, w]]
        D = A1 - A2
        anchor.append((trace(A1) + trace(A2) - root(2 * trace(D @ D) - trace(D) ** 2)) / 2)
    polar = sum(Z[:, :, hh, hh, hh].real for hh in range(3))
    vol = sv.prod(-1) ** 2
    return dict(core6=T.stack(giv + anchor).amin(0), g1=T.stack(giv).amin(0),
                core4=T.stack([polar] + anchor).amin(0), vol=vol)


def features(c, R, Y, extended=True, g=None, S=None, Ybar=None):
    b, n = c.shape
    dev = c.device
    ix = indices(n, dev)
    k, i, j = ix['rows'].T
    if g is None: g = geometry(c, R, Y, S, Ybar)
    Q, t, x, h, phi, phihat = g['Q'], g['t'], g['x'], g['h'], g['phi'], g['phihat']
    s, S, a, q, p, B, Ybar = g['s'], g['S'], g['a'], g['q'], g['p'], g['B'], g['Ybar']
    cols, names, kinds, inA = [], [], [], []

    def add(name, val, kind, A=True):
        cols.append(val); names.append(name); kinds.append(kind); inA.append(A)

    ck = c[:, k]; m = 3 - ck
    sk, si, sj = s[:, k], s[:, i], s[:, j]
    Sx = S[:, None].expand_as(sk)
    condj = m * sj + ck * sk
    condi = m * si + ck * sk
    conds = (condi + condj) / 2
    tki, tkj, xki, hkj, hki = t[:, k, i], t[:, k, j], x[:, k, i], h[:, k, j], h[:, k, i]
    pki, pkj, qki, aki = p[:, k, i], p[:, k, j], q[:, k, i], a[:, k, i]
    phi_i, phi_j = phi[:, k, i], phi[:, k, j]
    Dki = outer(phi_i)
    Bki, Yk = B[:, k, i], Y[:, k]
    one = T.ones_like(ck)
    W1 = {'1': one}
    Wk = {'1': one, 'c_k': ck}
    Wkt = {'1': one, 'c_k': ck, 't_ki': tki}
    Wki = {'1': one, 'c_k': ck, 't_ki': tki, 'x_ki': xki}

    def addw(name, val, kind, W, A=True):
        for wn, wv in W.items():
            add(name + ' *' + wn, wv * val, kind, A)

    add('tau', -condj, 'tau')
    ix_tr = ix['triples']
    if n >= 3:
        L = losses(R, Y, g, ix_tr)
        vol = L['vol'][:, ix['tpos']] * ix['distinct']
    else:
        zero = T.zeros((b, 1), dtype=c.dtype, device=dev)
        L = dict(core6=zero, g1=zero, vol=zero)
        vol = T.zeros_like(ck)
    # ---------------- free columns (zero expectation)
    addw('pivot trace', 3 * sk - condj, 'free', W1)
    addw('inclusion', m * m / 2 * vol * (si + sj + sk) - condj, 'free', W1)
    addw('line total', 3 * m * qki - condj, 'free', W1)
    addw('unit', Sx - condj, 'free', W1)
    addw('row Parseval', m * m * a[:, i, j] + m * ck * qki - m * si, 'free', Wki)
    fset = {'p': pki, 'q': qki, 'a_ki': aki, 's_i': si, 's_k': sk}
    ip = dot(phi_i, phi_j)
    for fn, fv in fset.items():
        addw('radial ' + fn, fv * (tkj - 2 / m), 'free', Wk)
        addw('vector ' + fn, ip.real * hkj * fv, 'free', Wk)
        addw('vector im ' + fn, ip.imag * hkj * fv, 'free', Wk)
    planes = {'B': Bki, 't B': tki[..., None, None] * Bki, 'p D': pki[..., None, None] * Dki,
              'q D': qki[..., None, None] * Dki, 's D': si[..., None, None] * Dki,
              'a_ki D': aki[..., None, None] * Dki, 'Jordan B D': (Bki @ Dki + Dki @ Bki) / 2,
              'Yk': Yk, 't Yk': tki[..., None, None] * Yk, 'Jordan Yk D': (Yk @ Dki + Dki @ Yk) / 2}
    for hn, H in planes.items():
        addw('plane ' + hn, m * qf(phi_j, H) - trace(H), 'free', Wk)
    hphi = hkj[..., None] * phi_j
    offs = {'B phi': mv(Bki, phi_i), 'Yk phi': mv(Yk, phi_i), 'Q Yi rk': mv(Q[:, k] @ Y[:, i], g_R(R, k))}
    for on, w in offs.items():
        z = dot(hphi, w)
        addw('offdiag re ' + on, z.real, 'free', Wk)
        addw('offdiag im ' + on, z.imag, 'free', Wk)
    ybr = g['ybr']
    addw('bary q', m * qki - 3 * ybr[:, k], 'free', Wk)
    addw('bary plane', m * qf(phi_j, Bki) - qf(phi_j, 3 * Ybar[:, None] - ck[..., None, None] * Yk), 'free', Wk)
    addw('bary a', m * a[:, i, j] + ck * a[:, k, j] - 3 * ybr[:, j], 'free', Wk)
    if extended:
        pm = p[..., None, None]
        B2 = (B @ B) / T.where(pm > 0, pm, T.ones_like(pm))
        d = ((s ** 2 - trace(Y @ Y)) / 2).clamp_min(0)
        C = sqrt_rank2(B, Q[:, :, None], x * d[:, None, :])
        U = sqrt_rank2(Y, Q, d)
        vec = mv(C, phi)
        rb = root(pm) * C
        ext = {'B2/p': B2[:, k, i], 'sqrt(p) sqrt(B)': rb[:, k, i], 'sqrt(B) D sqrt(B)': outer(vec[:, k, i])}
        for hn, H in ext.items():
            addw('plane ' + hn, m * qf(phi_j, H) - trace(H), 'free', Wk, A=False)
        for hn in ('B2/p', 'sqrt(p) sqrt(B)'):
            z = dot(hphi, mv(ext[hn], phi_i))
            addw('offdiag re ' + hn, z.real, 'free', Wk, A=False)
        sd = root(d)[:, i]
        addw('radial sqrt det', sd * (tkj - 2 / m), 'free', Wk, A=False)
        addw('vector sqrt det', ip.real * hkj * sd, 'free', Wk, A=False)
    # ---------------- nonnegative columns
    DP, baa = g['DP'], g['baa']
    for (u, v, nm) in ((k, i, 'k,i'), (i, k, 'i,k'), (i, j, 'i,j')):
        addw('eqP ' + nm, DP[:, u, v], 'pos', Wki)
        addw('baa ' + nm, baa[:, u, v], 'pos', Wki)
    for (u, nm) in ((k, 'k'), (i, 'i')):
        addw('mcut ' + nm, s[:, u] - MCUT * Sx, 'pos', Wkt)
        addw('upper trace ' + nm, UT * Sx - s[:, u], 'pos', Wkt)
        addw('bary eqP ' + nm, g['DPbar'][:, u], 'pos', Wk)
        addw('bary upper ' + nm, g['utbar'][:, u], 'pos', Wk)
    beta = pki / 2 + m * tkj * g['Copt'][:, k, j] / 2 - (sk + si + m * tkj * sj / 2) / 12
    addw('B2', beta, 'pos', Wki)
    Rk, Ri = g_R(R, k), g_R(R, i)
    for an, u in (('r_k', Rk), ('r_i', Ri), ('phihat_ki', phihat[:, k, i])):
        addw('J ' + an, jterm(c, R, Y, u, k, j, m, ck, condj), 'pos', Wki)
    z = dot(phihat[:, k, i], phihat[:, k, j])
    tt = tki * tkj
    for deg, order in KERNELS:
        K = (z ** order).real * jacobi(deg, order, 2 * z.abs() ** 2 - 1)
        for power in (1, 2):
            addw(f'kernel {deg} {order} {power}', tt ** power * K * Sx, 'pos', Wk)
    if extended:
        H = (U.flatten(-2).conj() @ U.flatten(-2).transpose(-1, -2)).real
        V = U[:, None] @ Q[:, :, None]

        def overlap(Fm): return dot(Fm[:, k, i].flatten(-2), Fm[:, k, j].flatten(-2)).real

        def restore(pair, ki, kj, kk): return m * m * pair + m * ck * (ki + kj) + ck ** 2 * kk
        Fk = V[:, k, k]
        proj = restore(overlap(V), dot(Fk.flatten(-2), V[:, k, i].flatten(-2)).real,
                       dot(Fk.flatten(-2), V[:, k, j].flatten(-2)).real, trace(Fk.mH @ Fk))
        gg = root(pki * pkj)
        avgp = (pki + pkj) / 2
        low = hki * hkj * ip.real
        zz = ip / root(tt).clamp_min(1e-15)
        add('global Bessel', 2 * conds - restore(H[:, i, j], H[:, k, i], H[:, k, j], sk), 'pos', False)
        add('projected Bessel', 2 * (m * avgp + ck * sk) - proj, 'pos', False)
        add('centered first mode', (avgp - gg) / m - low * gg, 'pos', False)
        add('centered Bloch mode', 2 * (avgp - gg) / m - tt * (2 * zz.abs() ** 2 - 1) * gg, 'pos', False)
        factors = {'p': gg, 'q': root(qki * q[:, k, j]), 'a_ki': root(aki * a[:, k, j]),
                   'B root': overlap(C), 'global HS': H[:, i, j], 'trace': root(si * sj)}
        for deg, order in KERNELS:
            K = (z ** order).real * jacobi(deg, order, 2 * z.abs() ** 2 - 1)
            for power in (1, 2):
                for fn, fv in factors.items():
                    add(f'K {deg} {order} {power} {fn}', tt ** power * K * fv, 'pos', False)
        an = root(2 * trace(Y @ Y) - s ** 2)
        addw('aniso cut', m * an[:, i] + ck * an[:, k] - ANISO * condi, 'pos', Wk, A=False)
        e = T.linalg.eigh(Y)[1][..., 2]
        addw('J emax_k', jterm(c, R, Y, e[:, k], k, j, m, ck, condj), 'pos', Wk, A=False)
    pre = m * m / 2 * vol
    add('loss Core-6', pre * L['core6'][:, ix['tpos']], 'loss')
    add('loss G1', pre * L['g1'][:, ix['tpos']], 'loss')
    mat = T.stack(cols, -1)
    prob = ck * c[:, i] * c[:, j] / (3 * m * m)
    ng = len(ix['keys'])
    summed = T.zeros((b, ng, mat.shape[-1]), device=dev, dtype=mat.dtype)
    summed.index_add_(1, ix['groups'], mat * prob[..., None])
    mass = T.zeros((b, ng), device=dev, dtype=mat.dtype)
    mass.index_add_(1, ix['groups'], prob)
    return dict(mat=mat, summed=summed / mass[..., None], prob=prob, mass=mass,
                names=names, kinds=kinds, inA=inA, keys=ix['keys'])


def g_R(R, idx): return R[:, idx]


def jterm(c, R, Y, u, k, j, m, ck, condj):
    """m |<u|r_j>|^2 <u|Y_j|u> + c_k |<u|r_k>|^2 <u|Y_k|u> - COST cond_j  (E_j = J_Y(u) - COST S)."""
    xj = dot(u, R[:, j]).abs() ** 2
    xk = dot(u, R[:, k]).abs() ** 2
    return m * xj * qf(u, Y[:, j]) + ck * xk * qf(u, Y[:, k]) - COST * condj
