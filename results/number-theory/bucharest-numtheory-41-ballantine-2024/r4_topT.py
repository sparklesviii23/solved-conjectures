# r4_topT.py -- Theorem T' certificate: Conjecture 5(ii) for 1/2 <= delta = d/n <= delta_max, d = n - j.
# Not peer reviewed.  Derivation: proof_r4.md, Section 2.  Every quantity is an upper or lower bound valid for
# all real (n, delta) in a box [n_lo, n_hi] x [delta_a, delta_b] (n_hi may be infinity).
#
# Condition (T'):  n(d+1) [ E[1/X] E[(X-b)^2/X] + nu + nu_x + rho_n ]  <=  E[X] (j - E[i]),
# with pi(s,i) = w(s,i) B_n(s,i)/f_w on I = {0 <= i <= s <= d}.  Bulk s <= S (exact table of e_ip(s)),
# mid tail S < s <= theta2 n (Boltzmann/Chernoff bound), far tail s > theta2 n (falling-factorial integrals).
#
# Usage: python -I r4_topT.py TABLE.bin SMAXTABLE [mode]
import sys, math
import numpy as np
from mpmath import mp, mpf, log, exp, sqrt, pi
mp.dps = 30

# ---------------------------------------------------------------- table
def load_table(fn, S):
    raw = np.fromfile(fn, dtype=np.float64)
    assert raw.size >= (S + 1) * (S + 2) // 2, "table too small"
    M = np.full((S + 1, S + 1), -np.inf)
    off = 0
    for s in range(S + 1):
        M[s, :s + 1] = raw[off:off + s + 1]
        off += s + 1
    return M          # M[s, i] = log e_ip(s)  (-inf for i > s)

# ---------------------------------------------------------------- Boltzmann k-sums (rigorous: all factors < 1)
def logF(x, y, z=1):
    """Upper bound for log prod_k 1/(1 - z(1+k y) x^k) (float64 k-sum, relative safety 1e-9 plus 1e-12;
    asserts every factor is < 1; (1+ky)x^k is log-concave in k, so the terms are unimodal and the sum is
    continued until they are decreasing and below 1e-40, the rest being < 1e-30 since x <= 0.999)."""
    x = float(x); y = float(y); z = float(z)
    assert 0 < x <= 0.999
    K = 64
    while True:
        k = np.arange(1, K + 1, dtype=float)
        r = z * (1 + k * y) * np.exp(k * math.log(x))
        if r[-1] < 1e-40 and r[-1] < r[-2]:
            break
        K *= 2
    if np.max(r) >= 1:
        raise AssertionError("divergent")
    v = float(np.sum(-np.log1p(-r)))
    return mpf(v * (1 + 1e-9) + 1e-12 + 1e-30)

def boltz_mom(q, y):
    q = float(q); y = float(y)
    k = np.arange(1, 200000, dtype=float)
    qk = q**k; r = (1 + k*y)*qk
    a = 1/(1 - r)
    Es = np.sum(k*r*a); Vs = np.sum(k*k*r*a*a)
    return Es, math.sqrt(Vs)

# ---------------------------------------------------------------- closed forms
def L(c, sg):
    """int_0^sg log(c - v) dv  for 0 <= sg <= c."""
    c = mpf(c); sg = mpf(sg)
    t = (c - sg) * log(c - sg) if c - sg > 0 else mpf(0)
    return c * log(c) - t - sg

def geo(r, S, p):
    """sum_{s > S} s^p r^s for p = 0, 1, 2 (exact closed forms), 0 < r < 1."""
    r = mpf(r); S = mpf(S); a = S + 1
    if p == 0:
        return r**a / (1 - r)
    if p == 1:
        return r**a * (a / (1 - r) + r / (1 - r)**2)
    return r**a * (a*a / (1 - r) + 2*a * r / (1 - r)**2 + r * (1 + r) / (1 - r)**3)

def H2(x):
    x = mpf(x)
    return -x*log(x) - (1-x)*log(1-x)

C = pi * sqrt(mpf(2) / 3)

_FAR = {}
def far_chunks(da_f, db_f, theta2, mu, nsel=5000, nchunk=200):
    """Per sigma-chunk [s1, s2] of [theta2, delta_b]: (psi, cst) with
       sum_{s in chunk} T(s) <= n exp(cst + n psi) for every n (T(s) = sum over mu |- s with
       l(mu) <= n+1-s, all i, of e_i(mu) B_n(s,i)/C(n,d)).  Parameters chosen to minimise cst + nsel psi."""
    key = (da_f, db_f, theta2, nsel)
    if key in _FAR:
        return _FAR[key]
    dA = mpf(da_f); dB = mpf(db_f)
    def gb(v):
        return log((dB - v) / (1 - v))
    def Gb(sg):
        return L(dB, sg) - L(1, sg)
    XF = [mpf(v) for v in ('0.6', '0.8', '0.9', '0.95', '0.98', '0.99', '0.995', '0.999')]
    # geometric chunk edges (ratio 1.03) from theta2 to delta_b: the exponent is ~ sigma log(delta(2-delta)) for
    # small sigma, so chunk widths must be a small fraction of sigma
    edges = [mpf(theta2)]
    while edges[-1] < dB:
        edges.append(min(dB, edges[-1] * mpf('1.03'), edges[-1] + mpf('0.003')))
    nchunk = len(edges) - 1
    out = []
    for k in range(nchunk):
        s1, s2 = edges[k], edges[k + 1]
        base = gb(0) - gb(s1)
        best = None
        ZS = [mpf(1)] if s1 < mpf('0.45') else [mpf(v) for v in ('1', '0.8', '0.6', '0.45', '0.3')]
        for z in ZS:
            zc = -(1 - s1) * log(z); zcst = -log(z)
            if s2 < dA - mpf('1e-6'):
                def hh(v):
                    return log((1 - dA - v) / (1 - s2 - v))
                def HH(io):
                    return L(1 - dA, io) - L(1 - s2, io)
                for io_fr in [mpf(v) / 8 for v in range(0, 8)]:
                    io = (1 - dA) * io_fr
                    y0 = exp(hh(io))
                    xmax2 = min(1 / (z * (1 + y0)), mpf('0.999'))
                    for xf in XF:
                        x = xmax2 * xf
                        try:
                            lF = logF(x, y0, z)
                        except AssertionError:
                            continue
                        psi = Gb(s1) + HH(io) - io * hh(io) - s2 * log(x) + zc
                        cst = base + hh(0) - hh(io) + lF + zcst
                        val = cst + nsel * psi
                        if best is None or val < best[0]:
                            best = (val, psi, cst)
            else:
                for xf in [mpf(v) / 20 for v in range(2, 20)]:
                    x = xf
                    try:
                        lF = logF(x, 1, z)
                    except AssertionError:
                        continue
                    psi = Gb(s1) - s2 * log(x) + zc
                    cst = base + lF + zcst
                    val = cst + nsel * psi
                    if best is None or val < best[0]:
                        best = (val, psi, cst)
            if best is not None and best[0] < -400:
                break
        assert best is not None
        val, psi, cst = best
        assert psi < 0, ("far tail exponent not negative", k, s1, s2, psi)
        out.append((s1, s2, psi, cst))
    _FAR[key] = out
    return out

# ---------------------------------------------------------------- one box
def check_box(LT, Stab, da, db, nlo, nhi, verbose=False):
    """nhi = None means infinity.  Returns (ok, ratio, info)."""
    da_f, db_f = float(da), float(db)
    inf = nhi is None
    # bulk size
    Es, sd = boltz_mom(db_f, 1 - da_f)
    S = int(min(Stab, math.floor(da_f * nlo / 2)))
    assert S <= da_f * nlo / 2, ("bulk too large for n_lo", S, da_f * nlo / 2)
    s = np.arange(S + 1, dtype=float)
    t = np.arange(S + 1, dtype=float)
    # factor 1: (delta n - t)/(n - t): increasing in delta and in n
    f1max = np.full(S + 1, db_f) if inf else (db_f * nhi - t) / (nhi - t)
    f1min = (da_f * nlo - t) / (nlo - t)
    with np.errstate(divide='ignore'):
        lf1max = np.log(np.maximum(f1max, 0)); lf1min = np.log(np.maximum(f1min, 0))
    c1max = np.concatenate([[0.0], np.cumsum(lf1max)[:-1]])      # sum_{t<s}
    c1min = np.concatenate([[0.0], np.cumsum(lf1min)[:-1]])
    # factor 2: ((1-delta) n - t)/(n - s - t): decreasing in delta, monotone in n -> corners
    SS, TT = np.meshgrid(s, t, indexing='ij')
    def f2(dl, n):
        if n is None:
            return np.full(SS.shape, 1 - dl)
        return ((1 - dl) * n - TT) / (n - SS - TT)
    f2max = np.maximum(f2(da_f, nlo), f2(da_f, nhi))
    f2min = np.minimum(f2(db_f, nlo), f2(db_f, nhi))
    with np.errstate(divide='ignore', invalid='ignore'):
        l2max = np.log(np.maximum(f2max, 0)); l2min = np.log(np.maximum(f2min, 0))
    c2max = np.concatenate([np.zeros((S + 1, 1)), np.cumsum(l2max, axis=1)[:, :-1]], axis=1)  # [s, i] sum_{t<i}
    c2min = np.concatenate([np.zeros((S + 1, 1)), np.cumsum(l2min, axis=1)[:, :-1]], axis=1)
    LW = LT[:S + 1, :S + 1]
    logRp = c1max[:, None] + c2max
    logRm = c1min[:, None] + c2min
    mask = np.isfinite(LW)
    shift = 0.0
    Wp = np.where(mask, np.exp(np.where(mask, LW + logRp, -np.inf) - shift), 0.0)
    Wm = np.where(mask & np.isfinite(logRm), np.exp(np.where(mask, LW + logRm, -np.inf) - shift), 0.0)
    assert np.all(np.isfinite(Wp)) and np.all(np.isfinite(Wm))
    SAFE_UP = 1 + 1e-9; SAFE_DN = 1 - 1e-9
    Ii = np.arange(S + 1, dtype=float)[None, :]
    Sv = s[:, None]
    Zlow = float(np.sum(Wm)) * SAFE_DN
    PB = float(np.sum(Wp)) * SAFE_UP + 1e-280
    # c0: approximate mean of a s - i under the lower weights
    amid = (1 - (da_f + db_f) / 2) / ((da_f + db_f) / 2)
    c0 = float(np.sum(Wm * (amid * Sv - Ii)) / np.sum(Wm))
    # u = N/((n+1) D), N/(n+1) in [Nlo, Nhi], D >= Dmin
    A_b = Sv * (1 - db_f) - Ii * db_f
    A_a = Sv * (1 - da_f) - Ii * da_f
    rr = nlo / (nlo + 1.0)
    Nlo = np.where(A_b >= 0, A_b * rr, A_b) - Ii / (nlo + 1.0)
    Nhi = np.where(A_a >= 0, A_a, A_a * rr)
    Dmin = da_f * nlo + 1 - Sv
    ulo = np.minimum(0, Nlo) / Dmin
    uhi = np.maximum(0, Nhi) / Dmin
    Xlo = 1 + ulo
    assert np.all(Xlo[mask] > 0)
    # a' = ((1-delta) n + c0)/(delta n + 1): corners
    def ap(dl, n):
        return (1 - dl) / dl if n is None else ((1 - dl) * n + c0) / (dl * n + 1)
    acs = [ap(dl, n) for dl in (da_f, db_f) for n in (nlo, nhi)]
    alo, ahi = min(acs), max(acs)
    V = np.maximum((alo * Sv - Ii - c0)**2, (ahi * Sv - Ii - c0)**2)
    kap = (db_f + 1.0 / (nlo + 1)) / (1 - Sv / (da_f * nlo + 1))**2
    Avar = float(np.sum(Wp * kap * V / Xlo)) * SAFE_UP + 1e-270
    AinvX = float(np.sum(Wp / Xlo)) * SAFE_UP + 1e-280
    AX = float(np.sum(Wm * Xlo)) * SAFE_DN
    Ai = float(np.sum(Wp * Ii)) * SAFE_UP + 1e-276
    # ------------------------------------------------ geometry of u on s <= theta2 n
    mu = max(1 - da_f, max(0.0, 2 * db_f - 1) + 1.0 / 5000)    # max(j, d+1-j) <= n mu (n >= 5000)
    # need theta2 * mu/(delta_a - theta2) <= 1/2 (X >= 1/2), theta2 <= delta_a/2, delta_b (1 + yM) < 1
    theta2 = min(da_f / 2, 0.5 * da_f / (mu + 0.5), 0.5 * (1 - db_f * (1 - da_f) / (1 - db_f))) * 0.999
    assert theta2 > 0
    muX = mu / (da_f - theta2)
    assert theta2 * muX <= 0.5 + 1e-12
    dA = mpf(da_f); dB = mpf(db_f); n0 = mpf(nlo)
    XF = [mpf(v) for v in ('0.5', '0.7', '0.8', '0.9', '0.95', '0.97', '0.98', '0.99', '0.995', '0.998', '0.999', '0.9995')]
    # ------------------------------------------------ mid tail S < s <= theta2 n  (absolute s chunks)
    Tm = mpf(0); Tm1 = mpf(0); Tm2 = mpf(0)
    mid_end = None if inf else theta2 * nhi
    if mid_end is None or mid_end > S:
        W = 100
        s1 = S + 1
        while True:
            last = (s1 > S + 20000) or (mid_end is not None and s1 + W - 1 >= mid_end)
            if last and mid_end is None:
                yc = mpf(1 - da_f) / (1 - theta2)
            else:
                s2 = s1 + W - 1 if not last else math.floor(mid_end)
                yc = mpf(1 - da_f) / (1 - min(mpf(s2) / nlo, mpf(theta2)))   # s <= theta2 n in the mid range
            damp = mpf(0) if inf else -mpf(1 - db_f) * s1 * (s1 - 1) / (2 * db_f * nhi)
            assert dB * (1 + yc) < 1
            xmax = 1 / (1 + yc)
            best = None
            for fr in XF:
                x = dB + (xmax - dB) * fr
                try:
                    lF = logF(x, yc)
                except AssertionError:
                    continue
                r = dB / x
                if last:
                    g0, g1, g2 = geo(r, s1 - 1, 0), geo(r, s1 - 1, 1), geo(r, s1 - 1, 2)
                else:
                    g0 = geo(r, s1 - 1, 0) - geo(r, s2, 0); g1 = geo(r, s1 - 1, 1) - geo(r, s2, 1)
                    g2 = geo(r, s1 - 1, 2) - geo(r, s2, 2)
                    g0, g1, g2 = g0 * (1 + mpf(10)**-20), g1 * (1 + mpf(10)**-20), g2 * (1 + mpf(10)**-20)
                val = exp(lF + damp) * g2
                if best is None or val < best[0]:
                    best = (val, exp(lF + damp) * g0, exp(lF + damp) * g1)
            assert best is not None, "mid tail: no admissible x"
            Tm += best[1]; Tm1 += best[2]; Tm2 += best[0]
            if last:
                break
            s1 += W
    # ------------------------------------------------ far tail s > max(S, theta2 n), s <= d (sigma chunks)
    sig0 = mpf(theta2) if (inf or theta2 * nhi > S) else mpf(S + 1) / nhi
    Tf = mpf(0); Tf_inv = mpf(0); Tf_var = mpf(0)
    for (s1, s2, psi, cst) in far_chunks(da_f, db_f, theta2, mu, nsel=nlo):
        if s2 <= sig0:
            continue
        mass = n0 * exp(cst + n0 * psi)                       # >= sum over the chunk of T(s), any n >= n_lo
        uX = s2 * mu / (dA - s2) if s2 < dA / 2 else mpf(10)
        if uX < mpf('0.9'):
            # |u| <= uX: n(d+1)(X-b)^2/X <= (delta_b + 1/n)(n uX + |c0|)^2/(1 - uX); total ~ n^3 e^{n psi}
            assert n0 * (-psi) >= 4, ("far tail monotonicity", nlo, psi)
            Tf_var += mass * (dB + 1 / n0) * (n0 * uX + abs(mpf(c0)))**2 / (1 - uX)
            Tf_inv += mass / (1 - uX)
        else:
            assert n0 * (-psi) >= 6, ("far tail monotonicity", nlo, psi)
            Tf_var += mass * (n0 + 3)**5
            Tf_inv += mass * (n0 + 1)
        Tf += mass
    # ------------------------------------------------ New (nu): z-marking, C(n,d) >= e^{n H(delta)}/(n+1)
    bestN = None
    for zf in [mpf(v) / 20 for v in range(1, 20)]:
        for xf in [mpf(v) / 20 for v in range(2, 20)]:
            z = zf; x = xf
            try:
                lFz = logF(x, 1, z)
            except AssertionError:
                continue
            E = max(-(1 - dl) * log(z) - dl * log(x) - H2(dl) for dl in (dA, dB))
            if E >= 0:
                continue
            val = 3 * log(n0 + 1) + lFz - log(x) + n0 * E
            if bestN is None or val < bestN[0]:
                bestN = (val, E)
    assert bestN is not None, "nu: no admissible (x,z)"
    assert n0 * (-bestN[1]) >= 3
    nuterm = exp(bestN[0]) / Zlow                      # >= n(d+1) nu
    nuxterm = (n0 + 1)**3 * Tf / Zlow
                                                     # >= n(d+1) nu_x
    # ------------------------------------------------ assemble
    Zl = mpf(Zlow); Zup = mpf(PB) + Tm + Tf
    EinvX = (mpf(AinvX) + 2 * Tm + Tf_inv) / Zl
    VarT = (mpf(Avar) + 4 * (dB + 1 / n0) * (muX**2 * Tm2 + mpf(c0)**2 * Tm) + Tf_var) / Zl
    EX = mpf(AX) / Zup
    Ei = (mpf(Ai) + Tm1 + n0 * Tf) / Zl
    A4 = 1 + dB + mpf(1) / 5000 + C / 4 * (1 + mpf(10)**-33) * mpf('1.0004') * (dB * sqrt(n0) + 1 / sqrt(n0)) + mpf(10)**-20
    lhs = EinvX * VarT + nuterm + nuxterm + A4
    rhs = EX * ((1 - dB) * n0 - Ei)
    # RHS - A4 increases in n (checked at n_lo):  E[X](1-delta_b) >= d A4/dn
    assert EX * (1 - dB) >= C / 4 * mpf('1.0004') * (1 + mpf(10)**-33) * dB / (2 * sqrt(n0))
    ok = rhs > 0 and lhs <= rhs * (1 - mpf(10)**-6)
    info = dict(S=S, Zlow=Zlow, EinvX=float(EinvX), VarT=float(VarT), EX=float(EX), Ei=float(Ei), A4=float(A4),
                nu=float(nuterm), nux=float(nuxterm), Tm=float(Tm), Tf=float(Tf), lhs=float(lhs), rhs=float(rhs),
                c0=c0, theta2=theta2)
    if verbose or not ok:
        print("  d[%.4f,%.4f] n[%d,%s] S=%d Zl=%.4g EinvX=%.4f Var=%.4g EX=%.4f Ei=%.3g A4=%.4g nu=%.1e nux=%.1e "
              "Tm=%.1e Tf=%.1e lhs=%.5g rhs=%.5g %s" % (da_f, db_f, nlo, 'inf' if inf else str(nhi), S, Zlow,
              float(EinvX), float(VarT), float(EX), float(Ei), float(A4), float(nuterm), float(nuxterm),
              float(Tm), float(Tf), float(lhs), float(rhs), "OK" if ok else "FAIL"), flush=True)
    return ok, float(lhs / rhs), info

def run(LT, Stab, d0, d1, bands, w0, wmin, log=print):
    """Cover [d0, d1] x bands by boxes, bisecting delta-intervals that fail.  Returns (ok, worst ratio, count)."""
    worst = 0.0; cnt = 0; allok = True
    for (nlo, nhi) in bands:
        stack = []
        a = d0
        while a < d1 - 1e-12:
            b = min(d1, a + w0); stack.append((a, b)); a = b
        stack.reverse()
        bandworst = 0.0
        while stack:
            a, b = stack.pop()
            try:
                ok, ratio, info = check_box(LT, Stab, a, b, nlo, nhi)
            except AssertionError as e:
                ok, ratio = False, float('inf')
                import traceback; e = repr(e) + " @ " + traceback.extract_tb(e.__traceback__)[-1].line
                if b - a <= wmin * 1.0000001:
                    log("  ASSERT d[%.6f,%.6f] n[%d,%s]: %s" % (a, b, nlo, nhi, e))
            if ok:
                cnt += 1; bandworst = max(bandworst, ratio)
            elif b - a > wmin * 1.0000001:
                m = (a + b) / 2; stack.append((m, b)); stack.append((a, m))
            else:
                log("  FAIL d[%.6f,%.6f] n[%d,%s] ratio=%.4f" % (a, b, nlo, nhi, ratio)); allok = False
        worst = max(worst, bandworst)
        log("band n[%d,%s] delta[%.4f,%.4f]: boxes so far %d, worst ratio %.4f" % (nlo, nhi, d0, d1, cnt, bandworst))
        sys.stdout.flush()
    return allok, worst, cnt

def geom_bands(n0, n1, ratio):
    out = []; a = n0
    while a < n1:
        b = min(n1, int(math.ceil(a * ratio))); out.append((a, b)); a = b
    out.append((n1, None))
    return out

if __name__ == "__main__":
    fn = sys.argv[1]; Stab = int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else "test"
    LT = load_table(fn, Stab)
    if mode == "test":
        for (da, db, nlo, nhi) in [(0.5, 0.5025, 5000, 6250), (0.7475, 0.75, 5000, 6250), (0.7975, 0.8, 5000, 6250)]:
            check_box(LT, Stab, da, db, nlo, nhi, verbose=True)
    elif mode == "cover":
        d0 = float(sys.argv[4]); d1 = float(sys.argv[5]); n0 = int(sys.argv[6]); n1 = int(sys.argv[7])
        rat = float(sys.argv[8]); w0 = float(sys.argv[9]); wmin = float(sys.argv[10])
        bands = geom_bands(n0, n1, rat)
        ok, worst, cnt = run(LT, Stab, d0, d1, bands, w0, wmin)
        print("RESULT delta[%.4f,%.4f] n >= %d: all boxes OK = %s, boxes = %d, worst lhs/rhs = %.4f" % (d0, d1, n0, ok, cnt, worst))
    elif mode == "bands":
        # explicit bands "a:b" (b = inf allowed):  python -I r4_topT.py TABLE S bands d0 d1 w0 wmin a:b a:b ...
        d0 = float(sys.argv[4]); d1 = float(sys.argv[5]); w0 = float(sys.argv[6]); wmin = float(sys.argv[7])
        bands = []
        for tok in sys.argv[8:]:
            a, b = tok.split(':'); bands.append((int(a), None if b == 'inf' else int(b)))
        ok, worst, cnt = run(LT, Stab, d0, d1, bands, w0, wmin)
        print("RESULT delta[%.4f,%.4f] bands %s: all boxes OK = %s, boxes = %d, worst lhs/rhs = %.4f"
              % (d0, d1, " ".join(sys.argv[8:]), ok, cnt, worst))
