#!/usr/bin/env python3
"""Worked examples and exact constants for the qutrit 141/200 section.

Standard library only.  Usage (assertions must stay enabled):

    python3 -ISB qutrit141_examples.py /abs/path/verify_conditional_pair.pyz [OUT.tex]

The script recomputes, with its own code, the numbers quoted in the paper:

  * the exact STAR constants w, h_*, and the repeated-draw polynomials
    h(x), d(x), b_X(x), b_Y(x), b_Z, U(x), V(x);
  * the small-minimum tail constants (polar majorant, R, root enclosure,
    lower bound on S, margin at m = 7/20);
  * one row cell and one node pair of the middle profile
    141-200_111-250_469-1000.json (conditional-pair checker);
  * one row cell and one node pair of the upper profile
    141_200-min-11_20-3_5.json (scalar pair-potential checker).

Each recomputed quantity is compared with the corresponding computation of
the archived checker modules (loaded from the archive, not imported from
disk).  If OUT.tex is given, a LaTeX fragment with the exact values is
written there.  Any mismatch raises AssertionError.
"""
import json
import sys
import types
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from math import comb, isqrt
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions.")

ARCH = sys.argv[1]
OUT = sys.argv[2] if len(sys.argv) > 2 else None
Z = ZipFile(ARCH)


def load(name, modname):
    m = types.ModuleType(modname)
    m.__file__ = name
    exec(compile(Z.read(name), name, "exec"), m.__dict__)
    sys.modules[modname] = m
    return m


SB = load("star_base.py", "star_base")
PR = load("pairs.py", "pairs")
CO = load("conditional.py", "conditional")
PV = load("previous.py", "previous")

TEX = []


def tex(line=""):
    TEX.append(line)


def brk(s, n=5):
    """Integers with more than 12 digits are printed in groups of five digits,
    counted from the right, separated by thin spaces where a line may break."""
    s = str(s)
    sign = "-" if s.startswith("-") else ""
    d = s.lstrip("-")
    if len(d) <= 12:
        return s
    head = len(d) % n
    groups = ([d[:head]] if head else []) + [d[i:i + n] for i in range(head, len(d), n)]
    return sign + r"\,\allowbreak{}".join(groups)


def fr(x):
    x = F(x)
    if x.denominator == 1:
        return brk(x.numerator)
    sign = "-" if x < 0 else ""
    if len(str(abs(x.numerator))) + len(str(x.denominator)) > 24:
        return sign + frl(abs(x))
    return sign + r"\tfrac{" + str(abs(x.numerator)) + "}{" + str(x.denominator) + "}"


def frl(x):
    """Inline a/b form, breakable."""
    x = F(x)
    if x.denominator == 1:
        return brk(x.numerator)
    return brk(x.numerator) + r"/\allowbreak{}" + brk(x.denominator)


def poly_str(co, var="x"):
    terms = []
    for j, k in enumerate(co):
        k = F(k)
        if not k:
            continue
        mon = "" if j == 0 else (var if j == 1 else var + "^{%d}" % j)
        if mon and abs(k) == 1:
            terms.append(mon if k > 0 else "-" + mon)
        else:
            terms.append((frl(k) if k > 0 else "-" + frl(-k)) + (r"\," + mon if mon else ""))
    if not terms:
        return "0"
    out = terms[0]
    for t in terms[1:]:
        out += (r" \allowbreak{}" + t) if t.startswith("-") else (r" \allowbreak{}+ " + t)
    return out


# ------------------------------------------------------------ Bernstein (own)
def power_to_bernstein(a, lo, hi):
    """Exact Bernstein coefficients on [lo,hi] of sum a_i x^i (own code)."""
    n = len(a) - 1
    # substitute x = lo + (hi-lo) y, expand in powers of y
    b = [F(0)] * (n + 1)
    for i, ai in enumerate(a):
        for kk in range(i + 1):
            b[kk] += F(ai) * comb(i, kk) * F(lo) ** (i - kk) * (F(hi) - F(lo)) ** kk
    # power basis in y on [0,1] -> Bernstein
    return [sum(F(comb(j, i), comb(n, i)) * b[i] for i in range(j + 1)) for j in range(n + 1)]


def nonneg_on(a, lo, hi, depth=0, stats=None):
    """Own subdivision test: True if sum a_i x^i >= 0 on [lo,hi]."""
    c = power_to_bernstein(a, lo, hi)
    if stats is not None:
        stats.append((lo, hi, min(c)))
    if min(c) >= 0:
        return True
    if min(c[0], c[-1]) < 0 or depth > 30:
        return False
    mid = (F(lo) + F(hi)) / 2
    return nonneg_on(a, lo, mid, depth + 1, stats) and nonneg_on(a, mid, hi, depth + 1, stats)


def polyval(a, x):
    return sum(F(k) * F(x) ** j for j, k in enumerate(a))


def polymul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += F(x) * F(y)
    return out


def interp_tensor(values, n1, n2):
    """Own exact 2D interpolation on the grid (i/n1, j/n2) -> Bernstein tensor."""
    # univariate: values at i/n -> power coefficients via Lagrange
    def lagrange_power(vals, n):
        pts = [F(i, n) for i in range(n + 1)]
        coeff = [F(0)] * (n + 1)
        for i, yi in enumerate(vals):
            basis = [F(1)]
            den = F(1)
            for j, xj in enumerate(pts):
                if j != i:
                    basis = polymul(basis, [-xj, F(1)])
                    den *= pts[i] - xj
            for k in range(n + 1):
                coeff[k] += yi * basis[k] / den
        return coeff

    def to_bern(vals, n):
        return power_to_bernstein(lagrange_power(vals, n), 0, 1)

    rows = [to_bern([values[a][b] for b in range(n2 + 1)], n2) for a in range(n1 + 1)]
    cols = [to_bern([rows[a][j] for a in range(n1 + 1)], n1) for j in range(n2 + 1)]
    return [[cols[j][i] for j in range(n2 + 1)] for i in range(n1 + 1)]


# ------------------------------------------------------------------ constants
V3 = F(141, 200)
ALPHA = (1 - V3) / 3
KAP = F(1, 2) - ALPHA
R = 3 / (1 - V3) - 2
PAR = SB.parameters(SB.STAR)
NAMES = "a b c e f g L H J K m j u T".split()
w, same, bx, by, U, V = PR.polynomials(V3)
a_, b_, c_, e_, f_, g_, L_, H_, J_, K_ = PAR[:10]
assert w == 2 * c_ / 3 - 4 * e_ / 9 + 2 * f_ / 9 + 2 * L_ / 3
assert same == F(1, 3) + 2 * a_ + 8 * b_ / 9 + 4 * H_ / 3
hpoly = [(x + y) / (3 * V3) for x, y in zip(U, V)]
dpoly = [x - (V3 - 1) * y for x, y in zip(U, hpoly)]
bz = -2 * (e_ + g_) / 3
# own recomputation of the repeated-draw polynomials from the STAR formulas
fx = [F(1, 9), F(-2, 3), F(1), F(0)]
fy = [F(-2, 9), F(2, 3), F(0), F(0)]
h_own = [F(1, 3) - b_ / 9 + H_ * fx[0] + 2 * H_ * fy[0], 2 * a_ + b_ + H_ * fx[1] + 2 * H_ * fy[1], H_ * fx[2], F(0)]
bx_own = [2 * (c_ + f_) / 3 + J_ * fx[0] + 2 * K_ * fy[0], 2 * L_ + J_ * fx[1] + 2 * K_ * fy[1], J_ * fx[2], F(0)]
by_own = [2 * (2 * e_ - c_) / 3 - 2 * L_ - 2 * K_ * fx[0] - J_ * fy[0],
          2 * (2 * g_ - f_) / 3 - 2 * K_ * fx[1] - J_ * fy[1], -2 * K_ * fx[2], F(0)]
d_own = [h_own[i] - bx_own[i] / 3 - by_own[i] / 3 - (2 * bz / 3 if i == 1 else 0) for i in range(4)]
assert h_own == hpoly and bx_own == list(bx) and by_own == list(by) and d_own == dpoly
U_own = [d_own[i] - (1 - V3) * h_own[i] for i in range(4)]
V_own = [(1 + 2 * V3) * h_own[i] - d_own[i] for i in range(4)]
assert U_own == list(U) and V_own == list(V)

print("v", V3, "alpha", ALPHA, "k", KAP, "R", R)
print("w", w, float(w), "h_*", same, float(same))
tex(r"% Generated by tools/qutrit141_examples.py -- do not edit by hand.")
tex(r"\paragraph{Exact STAR constants.} The ten STAR coefficients and the four")
tex(r"auxiliary parameters are, exactly,")
tex(r"\begin{center}\small\begin{tabular}{|c|p{0.62\textwidth}|}\hline")
for n, x in zip(NAMES, PAR):
    sym = (r"\mathsf{%s}" % n) if n in "a b c e f g L H J K".split() else (n + r"_\star")
    tex(r"$%s$ & $%s$ \\ \hline" % (sym, fr(x)))
tex(r"\end{tabular}\end{center}")
tex(r"Hence $w=%s\approx %.11f$ and $h_*=%s\approx %.11f$." % (fr(w), float(w), fr(same), float(same)))
tex(r"With $x=\tr(P_iP_j)$ the repeated-draw polynomials are")
tex(r"\begin{itemize}")
tex(r"\item $h(x)=%s$;" % poly_str(hpoly))
tex(r"\item $b_X(x)=%s$;" % poly_str(bx))
tex(r"\item $b_Y(x)=%s$;" % poly_str(by))
tex(r"\item $b_Z=%s$;" % frl(bz))
tex(r"\item $d(x)=%s$;" % poly_str(dpoly))
tex(r"\item $U(x)=%s$;" % poly_str(U))
tex(r"\item $V(x)=%s$." % poly_str(V))
tex(r"\end{itemize}")

# ----------------------------------------------------------------------- tail
B, C = F(33, 250), F(1602, 100000)
aa, bb = PV.polar_majorant(V3)
assert (aa, bb) == (B + C, 3 * B)
low_poly = [B, F(0), C - B - F(1, 2), F(1, 2)]          # u in [0, v]
high_poly = [B, V3 * (C - F(1, 2)), V3 / 2 - B, F(0)]   # u in [v, 1]
st1, st2 = [], []
assert nonneg_on(low_poly, 0, V3, stats=st1) and nonneg_on(high_poly, V3, 1, stats=st2)
assert all(PR.root_check(PR.int_coeff(p), lo, hi) for p, lo, hi in ((low_poly, F(0), V3), (high_poly, V3, F(1))))
# exact minimum of the convex quadratic on [v,1]
qa, qb, qc = high_poly[2], high_poly[1], high_poly[0]
ustar = -qb / (2 * qa)
qmin = qc - qb * qb / (4 * qa)
assert V3 <= ustar <= 1 and qmin > 0
lowv = polyval(low_poly, V3)
scale = 10 ** 8
fl = (R * scale ** 2).__floor__()
upper = F(1 + isqrt(fl), scale)
assert upper * upper > R > 1 and (upper - F(1, scale)) ** 2 <= R
lower = 4 * upper / (9 * (1 + upper) ** 2)
end = F(7, 20)
margin = (2 * (1 - V3) - V3 * end) / 3 - aa + bb * lower
assert margin > 0
print("tail: upper", upper, "lower", lower, "margin", margin, float(margin))
print("polar majorant: value at u=v", lowv, "quadratic minimum", qmin, "at", ustar)
tex(r"\paragraph{Tail constants.} $B_\star=%s$, $C_\star=%s$, $a_\star=B_\star+C_\star=%s$, $b_\star=3B_\star=%s$." % (fr(B), fr(C), fr(aa), fr(bb)))
tex(r"The first majorant polynomial $%s$ is nonnegative on $[0,v]$:" % poly_str(low_poly, "u"))
tex(r"its Bernstein coefficients on $[0,v]$ are all nonnegative (%d interval(s), least coefficient $%s$)," % (len(st1), fr(min(c for _, _, c in st1))))
tex(r"and its value at $u=v$ is $%s$." % fr(lowv))
tex(r"The second polynomial $%s$ is a convex quadratic" % poly_str(high_poly, "u"))
tex(r"with minimum $%s\approx %.3e$ at $u_*=%s\in[v,1]$." % (fr(qmin), float(qmin), fr(ustar)))
tex(r"$R=%s$, $\lfloor 10^{16}R\rfloor=%s$, $\bar r=%s$, $\bar r^2-R=%s>0$," % (fr(R), brk(fl), fr(upper), fr(upper * upper - R)))
tex(r"$\underline{S}=4\bar r/(9(1+\bar r)^2)=%s\approx %.10f$, and the margin at $m=7/20$ is" % (fr(lower), float(lower)))
tex(r"\[ \tfrac{2(1-v)-\tfrac{7}{20}v}{3}-a_\star+b_\star\underline{S}=%s\approx %.6e>0. \]" % (fr(margin), float(margin)))


# ------------------------------------------------------- middle-profile example
def load_profile(name):
    raw = Z.read(name)
    return json.loads(raw), raw


def row_values_middle(d, ip, js):
    v, ml, mh = map(F, (d["v"], d["ml"], d["mh"]))
    P = list(map(F, d["P"]))
    S = list(map(F, d["S"]))
    sc = d["scale"]
    table = {tuple(n): tuple(F(x, sc) for x in row) for n, row in zip(d["nodes"], d["values"])}
    mu, nu, h = map(F, d["multipliers"])
    corners = [table[ip + i, js + j] for i, j in product(range(2), repeat=2)]
    vals = []
    for i in range(4):
        th = F(i, 3)
        p = (1 - th) * P[ip] + th * P[ip + 1]
        line = []
        for j in range(3):
            ph = F(j, 2)
            s = (1 - ph) * S[js] + ph * S[js + 1]
            wts = ((1 - th) * (1 - ph), (1 - th) * ph, th * (1 - ph), th * ph)
            A, Bp, Cp, D, lam = [sum(k * r[g] for k, r in zip(wts, corners)) for g in range(5)]
            val = p * ((w - v) * s + 3 * v * same * s * p * p
                       + 3 * (A * (1 - p) + Bp * (F(1, 3) - p) + Cp / 3 + D * (1 - p * s))
                       + lam * (ALPHA * s - KAP * mh) + h * (2 * ALPHA - v * mh / 3)
                       - nu * (s - 1) - F(1, 10 ** 12)) - mu * (1 - 9 * p)
            line.append((p, s, val))
        vals.append(line)
    return corners, vals


MID = "middle/141-200_111-250_469-1000.json"
dm, rawm = load_profile(MID)
IPm, JSm = 0, 6
corners, vals = row_values_middle(dm, IPm, JSm)
bern = interp_tensor([[x[2] for x in line] for line in vals], 3, 2)
# compare with the archived transform
inv3, inv2 = SB.binverse(3), SB.binverse(2)
for i, j in product(range(4), range(3)):
    arch = sum(inv3[i][a] * inv2[j][b] * vals[a][b][2] for a, b in product(range(4), range(3)))
    assert arch == bern[i][j]
assert min(min(r) for r in bern) > 0
assert corners[1][4] >= corners[0][4] and corners[3][4] >= corners[2][4]
mu_m, nu_m, h_m = map(F, dm["multipliers"])
print("middle cell", (IPm, JSm), "min Bernstein", min(min(r) for r in bern))
Pm_ = list(map(F, dm["P"]))
Sm_ = list(map(F, dm["S"]))
tex(r"\paragraph{Middle example: row cell.} Profile \texttt{%s}, cell $(i_p,j_s)=(%d,%d)$," % (MID.replace("_", r"\_"), IPm, JSm))
tex(r"so $p\in[%s,%s]$, $s\in[%s,%s]$; $\mu=%s$, $\nu=%s$, $\eta=%s$, $m_h=%s$." % (
    fr(Pm_[IPm]), fr(Pm_[IPm + 1]), fr(Sm_[JSm]), fr(Sm_[JSm + 1]), fr(mu_m), fr(nu_m), fr(h_m), fr(F(dm["mh"]))))
tex(r"Corner values $(\Phi_0,\Phi_x,\Phi_y,\Phi_s,\lambda)$ (integers over $10^{10}$):")
tex(r"\begin{center}\small\begin{tabular}{|c|>{\raggedright\arraybackslash}p{0.8\textwidth}|}\hline")
for (i, j), cval in zip(product(range(2), repeat=2), corners):
    tex(r"$(%d,%d)$ & %s \\ \hline" % (IPm + i, JSm + j, ", ".join("$" + brk(int(x * 10 ** 10)) + "$" for x in cval)))
tex(r"\end{tabular}\end{center}")
tex(r"Row values $\rho(\theta_a,\varphi_b)$ at $\theta_a=a/3$, $\varphi_b=b/2$ and Bernstein coefficients $\beta_{ab}$:")
tex(r"{\scriptsize\begin{longtable}{|c|c|>{\raggedright\arraybackslash}p{0.40\textwidth}|>{\raggedright\arraybackslash}p{0.40\textwidth}|}\hline")
tex(r"$a$ & $b$ & $\rho(\theta_a,\varphi_b)$ & $\beta_{ab}$ \\ \hline")
for a, b in product(range(4), range(3)):
    tex(r"%d & %d & $%s$ & $%s$ \\ \hline" % (a, b, frl(vals[a][b][2]), frl(bern[a][b])))
tex(r"\end{longtable}}")
tex(r"All twelve coefficients are positive; the least is $%s\approx %.4e$." % (frl(min(min(r) for r in bern)), float(min(min(r) for r in bern))))
tex(r"The $\lambda$-monotonicity test reads $%s\ge %s$ and $%s\ge %s$." % (
    frl(corners[1][4]), frl(corners[0][4]), frl(corners[3][4]), frl(corners[2][4])))


# ------------------------------------------------------- middle pair example
def node_pair_data(d, n, m):
    v, ml, mh = map(F, (d["v"], d["ml"], d["mh"]))
    P = list(map(F, d["P"]))
    S = list(map(F, d["S"]))
    i, a = n
    j, b = m
    pl, ul = P[max(0, i - 1)], P[max(0, j - 1)]
    sl, sh = S[max(0, a - 1)], S[min(len(S) - 1, a + 1)]
    tl, th = S[max(0, b - 1)], S[min(len(S) - 1, b + 1)]
    c1 = 1 - 2 * ALPHA - ALPHA * tl / sh
    c2 = 1 - 2 * ALPHA - ALPHA * sl / th
    feas = pl * sl + ul * tl + (1 - pl - ul) * ml
    xmax = min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul)) if pl and ul else F(1)
    return dict(pl=pl, ul=ul, sl=sl, sh=sh, tl=tl, th=th, c1=c1, c2=c2, feas=feas, xmax=xmax,
                p=P[i], s=S[a], u=P[j], t=S[b], r1=sl / th, r2=tl / sh)


def own_polygon(c1, c2, r1, r2, v, xmax):
    """Own enumeration of the vertices of the (y,z) polygon as affine
    functions of x, with their feasibility intervals."""
    def lines_y(cap, other, rr):
        slope = cap * cap / (cap + other / rr) if cap else F(0)
        return [(cap, -slope), (F(1), F(-1))]
    yu, zu = lines_y(c1, c2, r1), lines_y(c2, c1, r2)
    r = min(1, r1, r2)
    taus = [F(1, 2), F(13, 20), F(4, 5), F(19, 20)]
    sums = [((1 + r) * v * (1 + t * t) / (2 * t) + 1 - r, -(1 + r) * v / (2 * t) - 1 + r) for t in taus]
    zero = (F(0), F(0))
    sub = lambda p, q: (p[0] - q[0], p[1] - q[1])
    cands = set()
    for y in [zero] + yu:
        for z in [zero] + zu:
            cands.add((y, z))
    for g in sums:
        for y in [zero] + yu:
            cands.add((y, sub(g, y)))
        for z in [zero] + zu:
            cands.add((sub(g, z), z))
    out = []
    for y, z in cands:
        cons = [y, z] + [sub(hh, y) for hh in yu] + [sub(hh, z) for hh in zu] + [sub(sub(g, y), z) for g in sums]
        lo, hi, ok = F(0), xmax, True
        for c0, c1_ in cons:
            if c1_ > 0:
                lo = max(lo, -c0 / c1_)
            elif c1_ < 0:
                hi = min(hi, -c0 / c1_)
            elif c0 < 0:
                ok = False
        if ok and lo <= hi:
            out.append((y, z, (lo, hi)))
    return sorted(out)


NODE_N, NODE_M = (0, 7), (6, 0)
pdm = node_pair_data(dm, NODE_N, NODE_M)
assert min(pdm["c1"], pdm["c2"]) >= 0 and pdm["feas"] <= 1
arch_poly = sorted(CO.polygon(pdm["c1"], pdm["c2"], pdm["r1"], pdm["r2"], V3, pdm["xmax"]))
mine = own_polygon(pdm["c1"], pdm["c2"], pdm["r1"], pdm["r2"], V3, pdm["xmax"])
assert mine == arch_poly, "polygon enumeration differs"
tablem = {tuple(n): tuple(F(x, dm["scale"]) for x in row) for n, row in zip(dm["nodes"], dm["values"])}
A1, B1, C1, D1, la = tablem[NODE_N]
E2, G2, H2, J2, lb = tablem[NODE_M]
p, s, u, t = pdm["p"], pdm["s"], pdm["u"], pdm["t"]
good = ALPHA * (la * t + lb * s) / 2
ONE, XX = (1, 0, 0, 0), (0, 1, 0, 0)
base = PR.plus((s * u + t * p, U), (s * p + t * u, V), (-A1 - E2 - D1 * t - J2 * s + good, ONE), (-B1 - G2 - good, XX))
one = PR.plus((s * u, by), (-s * p, bx), (-C1, ONE))
two = PR.plus((t * p, by), (-t * u, bx), (-H2, ONE))
charge = h_m + (la + lb) / 2
GRID = 10 ** 9
rows_pair = []
for y, z, (lo, hi) in mine:
    Ppoly = PR.plus((1, base), (y[0], one), (y[1], PR.variable_times(one)), (z[0], two), (z[1], PR.variable_times(two)))
    cost = tuple(charge * (s * ya + t * za) for ya, za in zip(y, z))
    arch_ok = CO.check_polar(Ppoly, cost, (lo, hi))
    assert arch_ok
    # own check: P(x) - ell(x) D(x) with u = sqrt(1-x), on an outward u-interval
    a0, a1, a2, a3 = map(F, Ppoly)
    D0, D1_ = cost
    first, last = (D0 + D1_) / 2, D1_ / 2
    upoly = [a0 + a1 + a2 + a3 - first, first, -a1 - 2 * a2 - 3 * a3 + last, -last, a2 + 3 * a3, F(0), -a3]
    if cost == (0, 0):
        st = []
        ok = nonneg_on([a0, a1, a2, a3], lo, hi, stats=st)
        enc = None
    else:
        def lo_sqrt(xq):
            return F(isqrt((xq.numerator * GRID ** 2) // xq.denominator), GRID)
        ulo = lo_sqrt(1 - hi)
        uh_floor = lo_sqrt(1 - lo)
        uhi = uh_floor if uh_floor * uh_floor == 1 - lo else uh_floor + F(1, GRID)
        assert ulo * ulo <= 1 - hi and uhi * uhi >= 1 - lo
        st = []
        ok = nonneg_on(upoly, ulo, uhi, stats=st)
        enc = (ulo, uhi)
    assert ok
    rows_pair.append((y, z, lo, hi, Ppoly, cost, upoly, enc, st))
print("middle pair", NODE_N, NODE_M, "vertices", len(mine), "charge", charge)
tex(r"\paragraph{Middle example: node pair.} Nodes $\mathbf n=%s$ and $\mathbf n'=%s$ of the same profile." % (str(NODE_N), str(NODE_M)))
tex(r"Neighbourhood data: $p_\ell=%s$, $s_\ell=%s$, $s_h=%s$ for $\mathbf n$; $p_\ell'=%s$, $s_\ell'=%s$, $s_h'=%s$ for $\mathbf n'$." % (
    fr(pdm["pl"]), fr(pdm["sl"]), fr(pdm["sh"]), fr(pdm["ul"]), fr(pdm["tl"]), fr(pdm["th"])))
tex(r"Caps $c_1=%s$, $c_2=%s$; ratio bounds $r_1=%s$, $r_2=%s$; $x_{\max}=%s$;" % (
    fr(pdm["c1"]), fr(pdm["c2"]), fr(pdm["r1"]), fr(pdm["r2"]), fr(pdm["xmax"])))
tex(r"normalisation test value $%s\le1$. Node values: $\lambda_{\mathbf n}=%s$, $\lambda_{\mathbf n'}=%s$, charge $\eta+(\lambda_{\mathbf n}+\lambda_{\mathbf n'})/2=%s$." % (
    fr(pdm["feas"]), frl(la), frl(lb), frl(charge)))
tex(r"The polygon has %d vertices $(y(x),z(x))$ (affine in $x$) with feasibility intervals:" % len(mine))
tex(r"{\scriptsize\begin{longtable}{|c|>{\raggedright\arraybackslash}p{0.29\textwidth}|>{\raggedright\arraybackslash}p{0.29\textwidth}|>{\raggedright\arraybackslash}p{0.29\textwidth}|}\hline")
tex(r"\# & $y(x)$ & $z(x)$ & $x$-interval \\ \hline")
for k, (y, z, lo, hi, *_r) in enumerate(rows_pair, 1):
    tex(r"%d & $%s$ & $%s$ & $[%s,%s]$ \\ \hline" % (k, poly_str(y), poly_str(z), frl(lo), frl(hi)))
tex(r"\end{longtable}}")
# show one vertex in full: the one with the most subdivisions, else the last with nonzero cost
show = max((r for r in rows_pair if r[7] is not None), key=lambda r: (len(r[8]), r[2]))
y, z, lo, hi, Ppoly, cost, upoly, enc, st = show
tex(r"For vertex $y(x)=%s$, $z(x)=%s$ on $[%s,%s]$:" % (poly_str(y), poly_str(z), frl(lo), frl(hi)))
tex(r"$\mathcal P(x)=%s$, and $\mathcal D(x)=%s$;" % (poly_str(Ppoly), poly_str(cost)))
tex(r"and $\mathcal P(1-u^2)-\tfrac{1-u}{2}\mathcal D(1-u^2)=%s$." % poly_str(upoly, "u"))
tex(r"The outward enclosure of $u=\sqrt{1-x}$ is $[%s,%s]$; the own Bernstein test used %d interval(s)," % (frl(enc[0]), frl(enc[1]), len(st)))
lc = min(c for _, _, c in st if c >= 0)
tex(r"with least coefficient on the accepted leaves $%s\approx %.4e$." % (frl(lc), float(lc)))

# ------------------------------------------------------- upper-profile example
UP = "upper/141_200-min-11_20-3_5.json"
du, rawu = load_profile(UP)
vU, mlU, mhU, PU, SU, tableU, muU, nuU, padU = PV.decode(du)
cellsU = list(PV.required_cells(vU, mlU, PU, SU))
IPu, JSu = 3, 1
assert (IPu, JSu) in cellsU
cornU = [tableU[IPu + i, JSu + j] for i, j in product(range(2), repeat=2)]
valsU = []
for i in range(4):
    th = F(i, 3)
    p = (1 - th) * PU[IPu] + th * PU[IPu + 1]
    line = []
    for j in range(3):
        ph = F(j, 2)
        s = (1 - ph) * SU[JSu] + ph * SU[JSu + 1]
        wts = ((1 - th) * (1 - ph), (1 - th) * ph, th * (1 - ph), th * ph)
        A, Bp, Cp, D = [sum(k * r[g] for k, r in zip(wts, cornU)) for g in range(4)]
        val = p * ((w - vU) * s + 3 * vU * same * s * p * p + 3 * (A * (1 - p) + Bp * (F(1, 3) - p) + Cp / 3 + D * (1 - p * s))
                   - nuU * (s - 1) - F(1, 10 ** 12)) - muU * (1 - 9 * p)
        line.append(val)
    valsU.append(line)
bernU = interp_tensor(valsU, 3, 2)
for i, j in product(range(4), range(3)):
    arch = sum(inv3[i][a] * inv2[j][b] * valsU[a][b] for a, b in product(range(4), range(3)))
    assert arch == bernU[i][j]
assert min(min(r) for r in bernU) > 0
print("upper cell", (IPu, JSu), "min Bernstein", min(min(r) for r in bernU))
tex(r"\paragraph{Upper example: row cell.} Profile \texttt{%s}, cell $(%d,%d)$," % (UP.replace("_", r"\_"), IPu, JSu))
tex(r"$p\in[%s,%s]$, $s\in[%s,%s]$, $\mu=%s$, $\nu=%s$, pad $=%s$, polar multiplier $0$." % (
    fr(PU[IPu]), fr(PU[IPu + 1]), fr(SU[JSu]), fr(SU[JSu + 1]), fr(muU), fr(nuU), fr(padU)))
tex(r"Corner potentials $(\Phi_0-\mathrm{pad},\Phi_x,\Phi_y,\Phi_s)$:")
tex(r"\begin{center}\small\begin{tabular}{|c|>{\raggedright\arraybackslash}p{0.8\textwidth}|}\hline")
for (i, j), cval in zip(product(range(2), repeat=2), cornU):
    tex(r"$(%d,%d)$ & %s \\ \hline" % (IPu + i, JSu + j, ", ".join("$" + frl(x) + "$" for x in cval)))
tex(r"\end{tabular}\end{center}")
tex(r"{\scriptsize\begin{longtable}{|c|c|>{\raggedright\arraybackslash}p{0.40\textwidth}|>{\raggedright\arraybackslash}p{0.40\textwidth}|}\hline")
tex(r"$a$ & $b$ & $\rho(\theta_a,\varphi_b)$ & $\beta_{ab}$ \\ \hline")
for a, b in product(range(4), range(3)):
    tex(r"%d & %d & $%s$ & $%s$ \\ \hline" % (a, b, frl(valsU[a][b]), frl(bernU[a][b])))
tex(r"\end{longtable}}")
tex(r"The least coefficient is $%s\approx%.4e$." % (frl(min(min(r) for r in bernU)), float(min(min(r) for r in bernU))))

# upper pair example
NU, MU = (3, 1), (4, 2)
pdu = node_pair_data(du, NU, MU)
assert min(pdu["c1"], pdu["c2"]) >= 0 and pdu["feas"] <= 1
Au, Bu, Cu, Du = tableU[NU]
Eu, Gu, Hu, Ju = tableU[MU]
p, s, u, t = pdu["p"], pdu["s"], pdu["u"], pdu["t"]
const = PR.plus((s * u + t * p, U), (s * p + t * u, V), (-Au - Eu - Du * t - Ju * s, ONE), (-Bu - Gu, XX))
first = PR.plus((s * u, by), (-s * p, bx), (-Cu, ONE))
second = PR.plus((t * p, by), (-t * u, bx), (-Hu, ONE))
cap1, cap2, xmax = pdu["c1"], pdu["c2"], pdu["xmax"]
cuts = sorted({F(0), xmax, min(xmax, 1 - cap1), min(xmax, 1 - cap2)})
ivals = list(zip(cuts, cuts[1:]))
rows_up = []
for lo, hi in ivals:
    def up(zp, cap):
        if hi <= 1 - cap:
            return PR.plus((cap, zp))
        assert lo >= 1 - cap
        return PR.plus((1, zp), (-1, PR.variable_times(zp)))
    Aa, Ab = up(first, cap1), up(second, cap2)
    for b1, b2 in product(range(2), repeat=2):
        poly = PR.plus((1, const), (b1, Aa), (b2, Ab))
        assert PR.root_check(PR.int_coeff(poly), lo, hi)
        st = []
        assert nonneg_on(poly, lo, hi, stats=st)
        rows_up.append((lo, hi, b1, b2, poly, st))
print("upper pair", NU, MU, "intervals", len(ivals), "polynomials", len(rows_up))
tex(r"\paragraph{Upper example: node pair.} Nodes $%s$ and $%s$: $c_1=%s$, $c_2=%s$, $x_{\max}=%s$." % (
    str(NU), str(MU), fr(cap1), fr(cap2), fr(xmax)))
tex(r"The cut points are $%s$. The four corner polynomials on each interval and their least own Bernstein coefficients are:" % ", ".join(frl(c) for c in cuts))
tex(r"{\scriptsize\begin{longtable}{|>{\raggedright\arraybackslash}p{0.19\textwidth}|c|>{\raggedright\arraybackslash}p{0.43\textwidth}|>{\raggedright\arraybackslash}p{0.19\textwidth}|}\hline")
tex(r"interval & $(\epsilon_1,\epsilon_2)$ & polynomial in $x$ & least coeff. \\ \hline")
for lo, hi, b1, b2, poly, st in rows_up:
    lc = min(c for _, _, c in st if c >= 0)
    tex(r"$[%s,%s]$ & $(%d,%d)$ & $%s$ & $%s\approx%.3e$ \\ \hline" % (frl(lo), frl(hi), b1, b2, poly_str(poly), frl(lc), float(lc)))
tex(r"\end{longtable}}")

if OUT:
    with open(OUT, "w") as fh:
        fh.write("\n".join(TEX) + "\n")
    print("wrote", OUT)
print("all worked examples recomputed and matched the archived checkers")
