"""Cutting-plane masters for the arsenal columns.  Every number produced here is float.

Masters (pair-merged summed groups, key tuple(sorted(set(t)))):
  A-Core-6, A-G1 : Master A columns (affine/concave in Y), tuples in the Master-A surviving set
                   (eq.(P), mcut, upper trace, B2, all-axis J, max weight); exact convex Y-oracle.
  B-Core-6, B-G1 : all columns, tuples additionally passing the anisotropy gate.
Separation: population of surviving tuples, perturbations through the radial eq.(P)/mcut
projection, two-sided SPSA on (V, A) parameters, Clarabel repair/oracle solves on worst frames.
"""
import argparse, json, math, time
from pathlib import Path
import numpy as np
import torch as T
from scipy.optimize import linprog
from features_arsenal import features, gates, geometry, outer, trace, indices, MCUT
import oracle_arsenal as OR

HERE = Path(__file__).resolve().parent
SIZES = (4, 5, 6, 7, 8, 9, 10, 12)
BIG = 1e4


# ---------------------------------------------------------------- frames and costs
def parseval(V):
    """V (b,3,n) complex -> Parseval frame rows (VV*)^{-1/2} V -> (c, R)."""
    G = V @ V.mH
    w, U = T.linalg.eigh(G)
    Gi = U @ T.diag_embed(w.clamp_min(1e-12).rsqrt().to(V.dtype)) @ U.mH
    W = Gi @ V
    c = (W.abs() ** 2).sum(-2)
    R = (W / c.sqrt()[:, None, :]).transpose(1, 2)
    return c, R


def hesse(dtype=T.complex128):
    w = complex(math.cos(2 * math.pi / 3), math.sin(2 * math.pi / 3))
    X = T.tensor([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=dtype)
    Zm = T.diag(T.tensor([1, w, w * w], dtype=dtype))
    seed = T.tensor([0, 1, -1], dtype=dtype) / 2 ** .5
    R = T.stack([T.linalg.matrix_power(X, a) @ T.linalg.matrix_power(Zm, b) @ seed for a in range(3) for b in range(3)])
    return T.full((9,), 1 / 3, dtype=T.float64), R


def costs_from(R, A):
    Q = T.eye(3, dtype=R.dtype) - outer(R)
    return Q @ A @ A.mH @ Q


def normalise(c, Y):
    return Y / (c * trace(Y)).sum(-1)[:, None, None, None]


def dp_smin(c, Y):
    s = trace(Y)
    diff = Y[:, None] - Y[:, :, None]
    L = T.linalg.eigvalsh(diff)[..., 0]
    DP = s[:, :, None] + L - (2 * s[:, :, None] + s[:, None, :]) / 12
    n = c.shape[1]
    DP = DP.masked_fill(T.eye(n, dtype=T.bool), 1e9)
    return DP.amin((-1, -2)), s.amin(-1)


def project(c, R, Yraw, iters=36, margin=1e-9):
    """Smallest alpha with (1-alpha) Yraw + alpha Q/6 inside eq.(P) and mcut (exact bisection, float)."""
    Yiso = (T.eye(3, dtype=R.dtype) - outer(R)) / 6

    def ok(alpha):
        Y = (1 - alpha)[:, None, None, None] * Yraw + alpha[:, None, None, None] * Yiso
        d, sm = dp_smin(c, Y)
        return (d >= margin) & (sm >= MCUT + margin)
    b = c.shape[0]
    lo = T.zeros(b); hi = T.ones(b)
    good0 = ok(lo)
    for _ in range(iters):
        mid = (lo + hi) / 2
        g = ok(mid)
        hi = T.where(g, mid, hi); lo = T.where(g, lo, mid)
    alpha = T.where(good0, T.zeros(b), hi)
    Y = (1 - alpha)[:, None, None, None] * Yraw + alpha[:, None, None, None] * Yiso
    return Y, alpha


def realise(V, A):
    c, R = parseval(V)
    Y = normalise(c, costs_from(R, A))
    Y, alpha = project(c, R, Y)
    return c, R, Y


def psd_sqrt(Y):
    w, U = T.linalg.eigh(Y)
    return U @ T.diag_embed(w.clamp_min(0).sqrt().to(Y.dtype)) @ U.mH


# ---------------------------------------------------------------- LP
def solve(data, bounds, active=()):
    A = data[:, :-1]; loss = data[:, -1]
    sel = np.unique(np.r_[np.arange(0, len(data), max(1, len(data) // 200)), np.array(active, int)])
    for it in range(200):
        r = linprog(np.eye(1, A.shape[1])[0], A_ub=A[sel], b_ub=-loss[sel], bounds=bounds, method='highs-ds')
        if not r.success: raise RuntimeError(r.message)
        err = A @ r.x + loss
        if err.max() < 2e-7: break
        new = np.flatnonzero(err > 5e-8)
        sel = np.union1d(sel, new[np.argsort(err[new])[-200:]])
    else:
        raise RuntimeError('finite master residual %g' % err.max())
    dual = -r.ineqlin.marginals
    mask = dual > 1e-10
    return r.x, sel[mask], dual[mask]


class Master:
    def __init__(self, name, cols, loss_col, names, kinds):
        self.name = name; self.cols = cols; self.loss_col = loss_col
        self.names = [names[a] for a in cols]
        kk = [kinds[a] for a in cols]
        self.bounds = [(0, None) if k == 'tau' else (-BIG, BIG) if k == 'free' else (0, BIG) for k in kk]
        self.rows = []; self.labels = []; self.active = []; self.x = None; self.tau = None
        self.history = []

    def add(self, summed_rows, labels):
        for r, l in zip(summed_rows, labels):
            self.rows.append(np.r_[r[self.cols], r[self.loss_col]]); self.labels.append(l)

    def fit(self):
        data = np.array(self.rows)
        self.x, self.active, self.dual = solve(data, self.bounds, self.active)
        self.tau = float(self.x[0])
        xs = self.x[1:]
        lo = np.array([b[0] if b[0] is not None else -np.inf for b in self.bounds[1:]])
        hi = np.array([b[1] if b[1] is not None else np.inf for b in self.bounds[1:]])
        self.at_bound = int((abs(xs) >= BIG * (1 - 1e-6)).sum())
        return self.tau

    def xdict(self):
        return {n: float(v) for n, v in zip(self.names, self.x)}

    def residual(self, summed):
        xt = T.as_tensor(self.x)
        return summed[..., self.cols] @ xt + summed[..., self.loss_col]

    def dump(self, path, casebook):
        sel = self.active
        lab = [self.labels[a] for a in sel]
        np.savez_compressed(path, rows=np.array(self.rows)[sel], weights=self.dual, multipliers=self.x,
                            bounds=np.array([(-np.inf if l is None else l, np.inf if h is None else h) for l, h in self.bounds]),
                            names=np.array(self.names), labels=np.array([json.dumps(l) for l in lab]))
        used = sorted({l[0] for l in lab})
        path.with_suffix('.json').write_text(json.dumps({u: casebook[u] for u in used}))


def pack(c, R, Y):
    c, R, Y = (np.asarray(v) for v in (c, R, Y))
    return {'c': c.tolist(), 'R': [R.real.tolist(), R.imag.tolist()], 'Y': [Y.real.tolist(), Y.imag.tolist()]}


# ---------------------------------------------------------------- main loop
def main():
    global SIZES
    ap = argparse.ArgumentParser()
    ap.add_argument('--device', choices=('cpu', 'cuda'), default='cpu')
    ap.add_argument('--rounds', type=int, default=6)
    ap.add_argument('--batch', type=int, default=24)
    ap.add_argument('--spsa', type=int, default=4)
    ap.add_argument('--oracle', type=int, default=6, help='oracle solves per Master-A per round')
    ap.add_argument('--repairs', type=int, default=12, help='fresh frames tried by repair per round')
    ap.add_argument('--seed', type=int, default=20261202)
    ap.add_argument('--output', default='run')
    ap.add_argument('--sizes', default=','.join(map(str, SIZES)), help='frame sizes; n <= 9 suffices by the nine-contact reduction')
    ap.add_argument('--masters', default='A-Core-6,A-G1,B-Core-6,B-G1')
    args = ap.parse_args()
    SIZES = tuple(int(v) for v in args.sizes.split(','))
    keep_masters = args.masters.split(',')
    dev = T.device(args.device)
    if dev.type == 'cuda':
        T.set_default_device(dev)
    T.set_num_threads(8)
    out = HERE / args.output; out.mkdir(exist_ok=True)
    gen = T.Generator().manual_seed(args.seed)
    rng = np.random.default_rng(args.seed)
    log = open(out / 'log.txt', 'a')

    def say(*a):
        msg = ' '.join(str(v) for v in a)
        print(msg, flush=True); log.write(msg + '\n'); log.flush()
    say('float run', time.strftime('%Y-%m-%d %H:%M:%S'), 'torch', T.__version__, 'device', dev, vars(args))
    casebook = {}
    population = {n: [] for n in SIZES}       # (V, A) parameter pairs of surviving tuples
    masters = None

    def evaluate(c, R, Y, tag, add=True, top=3):
        """Gate, featurise and add violated groups to the masters.  Returns residual maxima."""
        nonlocal masters
        g = gates(c, R, Y)
        f = features(c, R, Y, extended=True)
        if masters is None:
            names, kinds, inA = f['names'], f['kinds'], f['inA']
            ncol = len(names) - 2
            colsA = [a for a in range(ncol) if inA[a]]
            colsB = list(range(ncol))
            masters = [Master('A-Core-6', colsA, ncol, names, kinds), Master('A-G1', colsA, ncol + 1, names, kinds),
                       Master('B-Core-6', colsB, ncol, names, kinds), Master('B-G1', colsB, ncol + 1, names, kinds)]
            masters = [m for m in masters if m.name in keep_masters]
        keys = f['keys']
        summed = f['summed']
        res = []
        for m in masters:
            surv = g['survA'] if m.name.startswith('A') else g['survB']
            if m.x is None:
                score = T.full(summed.shape[:2], 1.0)
                top_m = summed.shape[1]
            else:
                top_m = top
                score = m.residual(summed)
            score = score.masked_fill(~surv[:, None], -1e4)
            val, idx = score.max(1)
            res.append(val)
            if not add: continue
            for b in range(c.shape[0]):
                if not bool(surv[b]): continue
                order = T.argsort(score[b], descending=True)[:top_m].tolist()
                picked = [o for o in order if float(score[b, o]) > 1e-7]
                if not picked: continue
                name = f'{tag}b{b}'
                if name not in casebook: casebook[name] = pack(c[b], R[b], Y[b])
                m.add(summed[b, picked].numpy(), [(name, *keys[o]) for o in picked])
        return T.stack(res), g

    # ---------------- initial pool: Hesse variants, repaired frames, perturbations
    cH, RH = hesse()
    VH = (RH * cH.sqrt()[:, None]).T[None]
    YH = (T.eye(3, dtype=RH.dtype) - outer(RH)) / 6
    ex = T.eye(3, dtype=RH.dtype)
    Y79 = T.stack([(121 / 200) * outer(ex[l // 3]) + (79 / 200) * (T.eye(3, dtype=RH.dtype) - outer(RH[l]) - outer(ex[l // 3]))
                   for l in range(9)])
    Y79 = normalise(cH[None], Y79[None])[0]
    for nm, Y in (('hesse-iso', YH), ('hesse-79', Y79)):
        r, g = evaluate(cH[None], RH[None], Y[None], nm)
        population[9].append((VH[0], psd_sqrt(Y)))
        say('float seed', nm, 'survA', bool(g['survA'][0]), 'survB', bool(g['survB'][0]))

    def fresh_frames(n, count):
        out_ = []
        for _ in range(count):
            kind = rng.integers(3)
            if kind == 0 or n < 4:
                V = T.randn((3, n), generator=gen) + 1j * T.randn((3, n), generator=gen)
            elif kind == 1:
                # Hesse subset / split plus noise
                base = VH[0]
                if n <= 9:
                    cols = rng.choice(9, n, replace=False)
                    V = base[:, cols].clone()
                else:
                    extra = rng.choice(9, n - 9, replace=True)
                    V = T.cat([base, base[:, extra]], 1)
                V = V + 0.15 * (T.randn(V.shape, generator=gen) + 1j * T.randn(V.shape, generator=gen))
            else:
                # one heavy ray near a flag plus a qubit-like rest
                V = T.randn((3, n), generator=gen) + 1j * T.randn((3, n), generator=gen)
                V[2, 1:] *= 0.15
                V[:2, 0] *= 0.15
                V[2, 0] = 3.0
            out_.append(V.to(T.complex128))
        return out_

    def try_repair(V, tag):
        c, R = parseval(V[None])
        if float(c.max()) >= 0.992831: return False
        val, Y, st = OR.repair(c[0].numpy(), R[0].numpy())
        if Y is None or val is None or val <= 1e-7: return False
        Yt = T.as_tensor(Y)[None]
        r, g = evaluate(c, R, Yt, tag)
        if bool(g['survA'][0]):
            population[c.shape[1]].append((V, psd_sqrt(Yt[0])))
            return True
        return False

    t0 = time.time()
    for n in SIZES:
        ok = sum(try_repair(V, f'init-n{n}-r{a}') for a, V in enumerate(fresh_frames(n, 6)))
        say('float init repair n=%d: %d/6 frames admit a Master-A surviving cost tuple' % (n, ok))
    say('float initial pool rows', [len(m.rows) for m in masters], '%.0fs' % (time.time() - t0))
    for m in masters:
        m.fit()
    say('float initial tau', {m.name: m.tau for m in masters})
    hist = []

    def perturb(n, count, sv, sa):
        pop = population[n]
        if not pop: return None
        pick = rng.integers(len(pop), size=count)
        V = T.stack([pop[a][0] for a in pick]); A = T.stack([pop[a][1] for a in pick])
        scale_v = T.as_tensor(rng.choice([0.02, 0.06, 0.15], size=count))[:, None, None]
        V = V + sv * scale_v * (T.randn(V.shape, generator=gen) + 1j * T.randn(V.shape, generator=gen))
        A = A + sa * scale_v[..., None] * (T.randn(A.shape, generator=gen) + 1j * T.randn(A.shape, generator=gen)) \
            * A.abs().mean((-1, -2), keepdim=True)
        return V, A

    for rnd in range(args.rounds):
        tr = time.time()
        maxres = np.full(len(masters), -np.inf); counts = np.zeros(len(masters), int); survs = 0; tried = 0
        oracle_log = []
        frame_scores = [[] for _ in masters]
        for n in SIZES:
            # fresh repairs keep the population diverse
            for a, V in enumerate(fresh_frames(n, max(1, args.repairs // len(SIZES)))):
                try_repair(V, f'r{rnd}n{n}rep{a}')
            P = perturb(n, args.batch, 1.0, 1.0)
            if P is None: continue
            V, A = P
            c, R, Y = realise(V, A)
            res, g = evaluate(c, R, Y, f'r{rnd}n{n}p')
            tried += c.shape[0]; survs += int(g['survA'].sum())
            for l in range(len(masters)):
                counts[l] += int((res[l] > -1e3).sum())
                maxres[l] = max(maxres[l], float(res[l].max()))
            for b in range(c.shape[0]):
                if bool(g['survA'][b]):
                    population[n].append((V[b], A[b]))
                    for l in range(len(masters)):
                        if float(res[l][b]) > -1e3:
                            frame_scores[l].append((float(res[l][b]), c[b], R[b], Y[b], V[b], A[b]))
            # two-sided SPSA on each master's worst start
            for l, m in enumerate(masters):
                if float(res[l].max()) <= -1e3: continue
                b0 = int(res[l].argmax())
                bv, ba = V[b0:b0 + 1].clone(), A[b0:b0 + 1].clone()
                cur = float(res[l][b0])

                def obj(vv, aa):
                    cc, RR, YY = realise(vv, aa)
                    rr, gg = evaluate(cc, RR, YY, 'spsa', add=False)
                    return rr[l]
                for step in range(args.spsa):
                    dv = T.randn(bv.shape, generator=gen).sign() + 1j * T.randn(bv.shape, generator=gen).sign()
                    da = T.randn(ba.shape, generator=gen).sign() + 1j * T.randn(ba.shape, generator=gen).sign()
                    h = 0.01
                    vals = obj(T.cat([bv + h * dv, bv - h * dv]), T.cat([ba + h * da, ba - h * da]))
                    if float(vals.min()) <= -1e3: continue
                    gr = float((vals[0] - vals[1]) / (2 * h))
                    lr = 0.02 / (abs(gr) + 1e-3)
                    nv, na = bv + lr * gr * dv, ba + lr * gr * da
                    cc, RR, YY = realise(nv, na)
                    rr, gg = evaluate(cc, RR, YY, f'r{rnd}n{n}s{l}{step}', add=True)
                    if float(rr[l][0]) > cur:
                        bv, ba, cur = nv, na, float(rr[l][0])
                        population[n].append((bv[0], ba[0]))
                maxres[l] = max(maxres[l], cur)
        # exact convex Y-oracle on Master A: worst frames by residual, plus Hesse
        for l, m in enumerate(masters):
            if not m.name.startswith('A'): continue
            loss = 'Core-6' if 'Core-6' in m.name else 'G1'
            cand = sorted(frame_scores[l], key=lambda z: -z[0])[:max(0, args.oracle - 1)]
            frames = [(cH, RH)] + [(z[1], z[2]) for z in cand]
            xd = m.xdict()
            for fi, (cf, Rf) in enumerate(frames):
                f0 = features(cf[None], Rf[None], (cand[fi - 1][3] if fi else YH)[None], extended=True)
                sc = m.residual(f0['summed'])[0]
                keys = f0['keys']
                tops = [keys[a] for a in T.argsort(sc, descending=True)[:2].tolist()]
                for key in tops:
                    to = time.time()
                    val, Yo, st = OR.oracle_row(cf.numpy(), Rf.numpy(), tuple(key), xd, loss)
                    if Yo is None:
                        oracle_log.append((m.name, fi, key, None, st)); continue
                    Yt = T.as_tensor(Yo)[None]
                    r, g = evaluate(cf[None], Rf[None], Yt, f'r{rnd}or{l}f{fi}k{"-".join(map(str, key))}')
                    oracle_log.append((m.name, fi, list(key), float(val), st, float(r[l][0]), bool(g['survA'][0]),
                                       round(time.time() - to, 2)))
                    maxres[l] = max(maxres[l], float(val))
                    if bool(g['survA'][0]):
                        population[cf.shape[0]].append((Rf.T * cf.sqrt()[None, :], psd_sqrt(Yt[0])))
        pre = {m.name: m.tau for m in masters}
        for m in masters:
            m.fit()
        post = {m.name: m.tau for m in masters}
        hist.append(dict(round=rnd + 1, tried=tried, survivorsA=survs, evaluated=counts.tolist(), max_residual=maxres.tolist(),
                         tau=post, rows=[len(m.rows) for m in masters], oracle=oracle_log, seconds=time.time() - tr))
        say('float round', rnd + 1, 'tau', {k: round(v, 9) for k, v in post.items()}, 'max residual vs previous x',
            [round(v, 6) for v in maxres], 'survA', survs, '/', tried, 'rows', [len(m.rows) for m in masters],
            'oracle best', max([o[3] for o in oracle_log if o[3] is not None] or [None]) if oracle_log else None,
            '%.0fs' % (time.time() - tr))
        for m in masters:
            m.dump(out / (m.name + '.npz'), casebook)
            np.save(out / (m.name + '-allrows.npy'), np.array(m.rows))
        (out / 'results.json').write_text(json.dumps(dict(args=vars(args), torch=T.__version__, history=hist,
                                                         tau={m.name: m.tau for m in masters},
                                                         active={m.name: len(m.active) for m in masters}), indent=1))
        # keep population bounded
        for n in SIZES:
            if len(population[n]) > 400:
                keep = rng.choice(len(population[n]), 400, replace=False)
                population[n] = [population[n][a] for a in keep]
    say('float done')


if __name__ == '__main__':
    main()
