"""Generate the indexed certificate tables for the #89 ququart bound v_4 >= 3/5.

Standard library only.  Usage:

    python3 -I ququart_tables.py TRY OUTDIR

TRY is research/hesse-n22/workspace/try at commit a8257b9.  OUTDIR receives
ququart35-profiles.tex and qutrit70-bands.tex.  The script reads the
sixteen ququart profiles and the nine nested 7/10 bands directly from the
bytes of free-mass-cover/ququart/transfer/verify_transfer.pyz (the nested
bands from its member qutrit.pyz), so every number is the number the
verifier reads.  All arithmetic uses fractions.Fraction.  The script does
not import or execute verifier code.  It recomputes, from the JSON data
alone, the cells that each verifier must check, the active nodes, and the
node pairs that survive the feasibility filters, and it reconstructs the
number of univariate pair polynomials.  It also checks that the loose
copies of the data files in the repository equal the archive members.
"""
import hashlib
import io
import json
import sys
import zipfile
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import lcm
from pathlib import Path

ARCHIVE = "free-mass-cover/ququart/transfer/verify_transfer.pyz"
LOOSE_Q4 = "free-mass-cover/ququart/transfer/profiles"
LOOSE_Q3 = "free-mass-cover/fixedframe/paircover/profiles"


def sha16(data):
    return hashlib.sha256(data).hexdigest()[:16]


def tex_frac(x):
    """Exact rational in LaTeX; integers over powers of ten as decimals."""
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    d = x.denominator
    k = 0
    while d % 10 == 0:
        d //= 10
        k += 1
    while d % 2 == 0 or d % 5 == 0:
        # complete to a power of ten if possible
        if d % 2 == 0:
            d //= 2
        else:
            d //= 5
        k += 1
    if d == 1 and k <= 12:
        n = x * 10**k
        assert n.denominator == 1
        s = str(abs(n.numerator)).rjust(k + 1, "0")
        s = s[:-k] + "." + s[-k:]
        return ("-" if x < 0 else "") + s
    sign = "-" if x < 0 else ""
    return f"{sign}{abs(x.numerator)}/{x.denominator}"


def math_frac(x):
    s = tex_frac(x)
    return s


# ---------------------------------------------------------------------------
# Ququart profiles (dimension 4, v = 3/5)
# ---------------------------------------------------------------------------

def q4_cells(v, ml, P, S):
    """Cells (i, j) required by the binary-test domain (Lemma lem:q4-basic)."""
    cells = []
    for i, p in enumerate(P[:-1]):
        lo = (1 - v) / (v * (3 - 4 * p))
        hi = (1 + 3 * v) / (1 - v + 4 * v * p)
        if p:
            hi = min(hi, ml + (1 - ml) / p)
        cells.extend((i, j) for j in range(len(S) - 1) if S[j] <= hi and S[j + 1] >= lo)
    return cells


def q4_interval(tests, xmax):
    lo, hi = F(0), xmax
    for a, b in tests:
        if b > 0:
            lo = max(lo, -a / b)
        elif b < 0:
            hi = min(hi, -a / b)
        elif a < 0:
            return None
        if lo > hi:
            return None
    return lo, hi


def q4_polygon(c1, c2, r, v, xmax, spread, e1, e2):
    """Vertices of the (y, z) polygon as affine functions of x, with domains."""
    sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
    zero, onem = (F(0), F(0)), (F(1), F(-1))
    ymax = [(c1, -e1), onem]
    zmax = [(c2, -e2), onem]
    sums = [((1 + r) * v * F(41, 40) + (1 - r), -(1 + r) * v * F(5, 8) - (1 - r))] if spread else []
    cand = set(product([zero, *ymax], [zero, *zmax]))
    for g in sums:
        for u in [zero, *ymax]:
            cand.add((u, sub(g, u)))
        for u in [zero, *zmax]:
            cand.add((sub(g, u), u))
    out = []
    for y, z in cand:
        tests = [y, z, *(sub(c, y) for c in ymax), *(sub(c, z) for c in zmax),
                 *(sub(sub(c, y), z) for c in sums)]
        dom = q4_interval(tests, xmax)
        if dom is not None:
            out.append((y, z, dom))
    return out


def q4_profile(name, raw):
    d = json.loads(raw)
    v, ml, mh = F(d["v"]), F(d["ml"]), F(d["mh"])
    P = [F(t) for t in d["P"]]
    S = [F(t) for t in d["S"]]
    scale = d["scale"]
    alpha = (1 - v) / 4
    R = 4 / (1 - v) - 3
    nodes = {tuple(n): tuple(F(z, scale) for z in row) for n, row in zip(d["nodes"], d["values"])}
    mu, nu = (F(t, scale) for t in d["moments"])
    eta, beta = F(d["eta"]), F(d["beta"])
    glob = F(d["global"])
    strategy = d.get("strategy", "previous")
    spread = bool(d["spread"])
    eigen = bool(d.get("eigen", False))
    omega = F(d.get("omega", 0))
    # Structural conditions checked by the verifier.
    cond = {
        "v<=3/5": 0 < v <= F(3, 5),
        "ml<=mh<=1": ml <= mh <= 1,
        "P0=0,Pend=1/4": P[0] == 0 and P[-1] == F(1, 4),
        "S0<=ml": S[0] <= ml,
        "Send>=R*mh": S[-1] >= R * mh,
        "increasing grids": all(a < b for seq in (P, S) for a, b in zip(seq, seq[1:])),
        "lambda>=0": all(z[-1] >= 0 for z in nodes.values()),
        "mu<=0": mu <= 0,
        "glob>=0": glob >= 0,
        "beta,eta>=0,sum<=1": beta >= 0 and eta >= 0 and beta + eta <= 1,
        "0<=omega<=1": 0 <= omega <= 1,
    }
    if strategy == "cheap":
        cond["1/16 is a P knot or outside"] = all(not (P[i] < F(1, 16) < P[i + 1]) for i in range(len(P) - 1))
    cells = q4_cells(v, ml, P, S)
    active = sorted({(i + a, j + b) for i, j in cells for a, b in product(range(2), repeat=2)})
    cond["all cell vertices are nodes"] = all(n in nodes for n in active)
    pairs = 0
    polys = 0
    for m, n in combinations_with_replacement(active, 2):
        i, j = m
        k, l = n
        pl, ul = P[max(0, i - 1)], P[max(0, k - 1)]
        sl, sh = S[max(0, j - 1)], S[min(len(S) - 1, j + 1)]
        tl, th = S[max(0, l - 1)], S[min(len(S) - 1, l + 1)]
        c1 = 1 - 3 * alpha - alpha * tl / sh
        c2 = 1 - 3 * alpha - alpha * sl / th
        if min(c1, c2) < 0 or pl * sl + ul * tl + (1 - pl - ul) * ml > 1:
            continue
        pairs += 1
        xmax = min(F(1), (1 - 4 * pl) * (1 - 4 * ul) / (16 * pl * ul)) if pl and ul else F(1)
        e1 = c1**2 / (c1 + c2 * th / sl) if eigen and c1 else F(0)
        e2 = c2**2 / (c2 + c1 * sh / tl) if eigen and c2 else F(0)
        polys += len(q4_polygon(c1, c2, min(1, sl / th, tl / sh), v, xmax, spread, e1, e2))
    lam_min = min(z[-1] for z in nodes.values())
    den = lcm(*(x.denominator for x in P + S))
    return dict(name=name, sha=sha16(raw), v=v, ml=ml, mh=mh, P=P, S=S, scale=scale,
                nodes=len(nodes), mu=mu, nu=nu, eta=eta, beta=beta, glob=glob,
                strategy=strategy, spread=spread, eigen=eigen, omega=omega,
                cells=len(cells), active=len(active), pairs=pairs, polys=polys,
                lam_min=lam_min, den=den, cond=cond, R=R)


# ---------------------------------------------------------------------------
# Nested qutrit bands (dimension 3, v = 7/10)
# ---------------------------------------------------------------------------

def q3_band(name, raw):
    d = json.loads(raw)
    assert "scale" in d, "only the exact serialization occurs in the archive"
    v, ml, mh = F(str(d["v"])), F(str(d["ml"])), F(str(d["mh"]))
    R = 3 / (1 - v) - 2
    alpha = (1 - v) / 3
    P = [F(t) for t in d["P"]]
    S = [F(t) for t in d["S"]]
    scale = d["scale"]
    coef = [F(t, scale) for t in d["coefs"]]
    pad = F(d["pad"])
    polar = F(d.get("polar", 0), scale)
    nodes = [tuple(n) for n in d["nodes"]]
    table = {n: tuple(coef[4 * k:4 * k + 4]) for k, n in enumerate(nodes)}
    mu, nu, unused = coef[-3], coef[-2], coef[-1]
    cond = {
        "P0=0,Pend=1/3": P[0] == 0 and P[-1] == F(1, 3),
        "S0<=ml": S[0] <= ml,
        "Send>=R*mh": S[-1] >= R * mh,
        "increasing grids": all(a < b for seq in (P, S) for a, b in zip(seq, seq[1:])),
        "mu<=0": mu <= 0,
        "len(coefs)=4*nodes+3": len(coef) == 4 * len(nodes) + 3,
        "polar>=0": polar >= 0,
    }
    cells = []
    for ip, p in enumerate(P[:-1]):
        upper = (1 + 2 * v) / (1 - v + 3 * v * p)
        if p:
            upper = min(upper, ml + (1 - ml) / p)
        lower = (1 - v) / (v * (2 - 3 * p))
        cells.extend((ip, js) for js in range(len(S) - 1) if S[js] <= upper and S[js + 1] >= lower)
    active = sorted({(ip + i, js + j) for ip, js in cells for i, j in product(range(2), repeat=2)})
    cond["all cell vertices are nodes"] = all(n in table for n in active)
    pairs = 0
    polys = 0
    for ni, nj in combinations_with_replacement(active, 2):
        i, a = ni
        j, b = nj
        pl, sl, sh = P[max(i - 1, 0)], S[max(a - 1, 0)], S[min(a + 1, len(S) - 1)]
        ul, tl, th = P[max(j - 1, 0)], S[max(b - 1, 0)], S[min(b + 1, len(S) - 1)]
        cap1 = 1 - 2 * alpha - alpha * tl / sh
        cap2 = 1 - 2 * alpha - alpha * sl / th
        if min(cap1, cap2) < 0 or pl * sl + ul * tl + (1 - pl - ul) * ml > 1:
            continue
        pairs += 1
        xmax = min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul)) if pl and ul else F(1)
        cuts = sorted({F(0), xmax, min(xmax, 1 - cap1), min(xmax, 1 - cap2)})
        polys += 4 * max(1, len(cuts) - 1)
    den = lcm(*(x.denominator for x in P + S))
    return dict(name=name, sha=sha16(raw), v=v, ml=ml, mh=mh, P=P, S=S, scale=scale,
                nodes=len(nodes), mu=mu, nu=nu, unused=unused, pad=pad, polar=polar,
                cells=len(cells), active=len(active), pairs=pairs, polys=polys, den=den,
                cond=cond, R=R)


# ---------------------------------------------------------------------------
# LaTeX output
# ---------------------------------------------------------------------------

def interval_tex(a, b):
    return f"$[{a.numerator}/{a.denominator},\\,{b.numerator}/{b.denominator}]$".replace("/1,", ",").replace("/1]", "]")


def fn(name):
    return "\\texttt{" + name.replace("_", "\\_") + "}"


def coverage(intervals, start):
    end = start
    chain = []
    for lo, hi in sorted(intervals):
        assert lo <= end, f"gap before {lo}"
        chain.append((lo, hi, end))
        end = max(end, hi)
    return end, chain


def write_q4(rows, path, archive_sha, loose_report):
    total = sum(r["cells"] for r in rows)
    lines = []
    w = lines.append
    w("% Generated by n22-package/tools/ququart_tables.py. Do not edit by hand.")
    w(f"% Source: {ARCHIVE} at a8257b9, SHA-256 {archive_sha}.")
    w(f"% Loose copies under {LOOSE_Q4}: {loose_report}.")
    w(f"% Total cells over the 16 profiles (recomputed from the JSON data): {total}.")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{The sixteen ququart profiles at $v=3/5$ (archive \\texttt{verify\\_transfer.pyz}, members \\texttt{profiles/*.json}). "
      "Columns: index; file; first 16 hex digits of the SHA-256 of the member; certified interval $[m_\\ell,m_h]$ of the normalized minimum trace; "
      "grid sizes $|P|\\times|S|$; stored nodes; cells required by Definition~\\ref{def:q4-profile}; active nodes (vertices of required cells); "
      "node pairs that are feasible in the sense of Definition~\\ref{def:q4-profile}; univariate pair polynomials (polygon vertices with nonempty domain). "
      f"All counts are recomputed from the JSON data by \\texttt{{tools/ququart\\_tables.py}}. The cells sum to {total}.}}")
    w("\\label{tab:ququart35-profiles}")
    w("\\begin{tabular}{rllcccccc}")
    w("\\hline")
    w("\\# & file & SHA-256 & $[m_\\ell,m_h]$ & $|P|\\times|S|$ & nodes & cells & active & pairs / polys\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        w(f"Q{k} & {fn(r['name'])} & \\texttt{{{r['sha']}}} & {interval_tex(r['ml'], r['mh'])} & "
          f"${len(r['P'])}\\times{len(r['S'])}$ & {r['nodes']} & {r['cells']} & {r['active']} & {r['pairs']} / {r['polys']}\\\\")
    w("\\hline")
    w(f"& total & & & & {sum(r['nodes'] for r in rows)} & {total} & & {sum(r['pairs'] for r in rows)} / {sum(r['polys'] for r in rows)}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    w("")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{Scalar parameters of the ququart profiles. All values are exact; decimals are exact decimal fractions. "
      "$\\mu,\\nu$ are the stored moments divided by the scale $10^{10}$; the node values $(A,B,C,D,\\lambda)$ are integers divided by $10^{10}$ and are given losslessly by the archive member named in Table~\\ref{tab:ququart35-profiles}. "
      "Strategy: \\emph{prev} uses the adaptive spare bounds of Lemma~\\ref{lem:q4-spare}; \\emph{cheap} and \\emph{direct} use Lemma~\\ref{lem:q4-conditional}. "
      "Checks: R = row inequality \\eqref{eq:q4-row} in tensor Bernstein form of bidegree $(3,2)$ on every required cell; "
      "P = pair inequality \\eqref{eq:q4-pair} on every vertex of the polygon cut out by $y,z\\ge0$, $y,z\\le1-x$, the binary caps (C1) and $x\\le x_{\\max}$; "
      "T = spread cap (C2') with the tangent at $\\sqrt{1-x}=4/5$; E = affine eigenvalue cap (C3'); "
      "all univariate pair checks are cubic Bernstein checks with bisection. "
      "Signs verified by the script: $\\mu\\le0$, $\\lambda\\ge0$ at every node, $\\gamma\\ge0$, $\\beta,\\eta\\ge0$, $\\beta+\\eta\\le1$; $\\omega=0$ in every profile. "
      "$L$ is the least common denominator of the $P$ and $S$ knots.}")
    w("\\label{tab:ququart35-parameters}")
    w("\\begin{tabular}{rlllllllll}")
    w("\\hline")
    w("\\# & strategy & $\\beta$ & $\\eta$ & $\\gamma$ (\\texttt{global}) & $\\mu$ & $\\nu$ & $\\min\\lambda$ & checks & $L$\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        checks = "R,P" + (",T" if r["spread"] else "") + (",E" if r["eigen"] else "")
        strat = {"previous": "prev", "cheap": "cheap", "direct": "direct"}[r["strategy"]]
        w(f"Q{k} & {strat} & ${tex_frac(r['beta'])}$ & ${tex_frac(r['eta'])}$ & ${tex_frac(r['glob'])}$ & "
          f"${tex_frac(r['mu'])}$ & ${tex_frac(r['nu'])}$ & ${tex_frac(r['lam_min'])}$ & {checks} & {r['den']}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    w("")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{Knot grids of the ququart profiles (exact). Every $P$ grid starts at $0$ and ends at $1/4$; "
      "every $S$ grid starts at or below $m_\\ell$ and ends at or above $7m_h$ (Definition~\\ref{def:q4-profile}).}")
    w("\\label{tab:ququart35-grids}")
    w("\\begin{tabular}{rp{0.30\\textwidth}p{0.58\\textwidth}}")
    w("\\hline")
    w("\\# & $P$ knots & $S$ knots\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        Ps = ", ".join(f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator) for x in r["P"])
        Ss = ", ".join(f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator) for x in r["S"])
        w(f"Q{k} & {Ps} & {Ss}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    path.write_text("\n".join(lines) + "\n")
    return total


def write_q3(rows, path, nested_sha, loose_report):
    total = sum(r["cells"] for r in rows)
    lines = []
    w = lines.append
    w("% Generated by n22-package/tools/ququart_tables.py. Do not edit by hand.")
    w(f"% Source: member qutrit.pyz of {ARCHIVE} at a8257b9, SHA-256 {nested_sha}.")
    w(f"% Loose copies under {LOOSE_Q3}: {loose_report}.")
    w(f"% Total cells over the 9 bands (recomputed from the JSON data): {total}.")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{The nine qutrit bands at $v=7/10$ (member \\texttt{qutrit.pyz} of \\texttt{verify\\_transfer.pyz}, members \\texttt{profiles/*.json}). "
      "Columns as in Table~\\ref{tab:ququart35-profiles}; cells are those required by Definition~\\ref{def:q3-band}; "
      "pair polynomials count the cubic checks of Lemma~\\ref{lem:q3-band} (four switch patterns on each piece of $[0,x_{\\max}]$). "
      f"All counts are recomputed from the JSON data. The cells sum to {total}.}}")
    w("\\label{tab:qutrit70-bands}")
    w("\\begin{tabular}{rllcccccc}")
    w("\\hline")
    w("\\# & file & SHA-256 & $[m_\\ell,m_h]$ & $|P|\\times|S|$ & nodes & cells & active & pairs / polys\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        w(f"B{k} & {fn(r['name'])} & \\texttt{{{r['sha']}}} & {interval_tex(r['ml'], r['mh'])} & "
          f"${len(r['P'])}\\times{len(r['S'])}$ & {r['nodes']} & {r['cells']} & {r['active']} & {r['pairs']} / {r['polys']}\\\\")
    w("\\hline")
    w(f"& total & & & & {sum(r['nodes'] for r in rows)} & {total} & & {sum(r['pairs'] for r in rows)} / {sum(r['polys'] for r in rows)}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    w("")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{Scalar parameters of the 7/10 bands (exact). $\\mu,\\nu$ are the stored coefficients \\texttt{coefs[-3]}, \\texttt{coefs[-2]} divided by $10^{10}$; "
      "\\texttt{coefs[-1]} is stored but not read by the exact decoder. $\\pi$ (\\texttt{polar}) is the multiplier of the optional polar row term; "
      "$\\delta$ (\\texttt{pad}) is subtracted from every stored $A$ potential. "
      "Checks: R = row inequality \\eqref{eq:q3-row} in tensor Bernstein form of bidegree $(3,2)$; "
      "P = pair inequality on the box $0\\le y\\le\\min(c_1,1-x)$, $0\\le z\\le\\min(c_2,1-x)$, $0\\le x\\le x_{\\max}$; "
      "the polar term is active when $\\pi>0$. Signs verified: $\\mu\\le0$, $\\pi\\ge0$. $L$ is the least common denominator of the knots.}")
    w("\\label{tab:qutrit70-parameters}")
    w("\\begin{tabular}{rllllll}")
    w("\\hline")
    w("\\# & $\\pi$ (\\texttt{polar}) & $\\delta$ (\\texttt{pad}) & $\\mu$ & $\\nu$ & unused \\texttt{coefs[-1]} & $L$\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        w(f"B{k} & ${tex_frac(r['polar'])}$ & ${tex_frac(r['pad'])}$ & ${tex_frac(r['mu'])}$ & ${tex_frac(r['nu'])}$ & "
          f"${tex_frac(r['unused'])}$ & {r['den']}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    w("")
    w("\\begin{table}[p]")
    w("\\centering\\scriptsize\\setlength{\\tabcolsep}{3pt}")
    w("\\caption{Knot grids of the 7/10 bands (exact). Every $P$ grid starts at $0$ and ends at $1/3$; "
      "every $S$ grid starts at or below $m_\\ell$ and ends at or above $8m_h$ (Definition~\\ref{def:q3-band}).}")
    w("\\label{tab:qutrit70-grids}")
    w("\\begin{tabular}{rp{0.30\\textwidth}p{0.58\\textwidth}}")
    w("\\hline")
    w("\\# & $P$ knots & $S$ knots\\\\")
    w("\\hline")
    for k, r in enumerate(rows, 1):
        Ps = ", ".join(f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator) for x in r["P"])
        Ss = ", ".join(f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator) for x in r["S"])
        w(f"B{k} & {Ps} & {Ss}\\\\")
    w("\\hline")
    w("\\end{tabular}")
    w("\\end{table}")
    path.write_text("\n".join(lines) + "\n")
    return total


def main():
    try_dir = Path(sys.argv[1]).resolve()
    out = Path(sys.argv[2]).resolve()
    raw = (try_dir / ARCHIVE).read_bytes()
    archive_sha = hashlib.sha256(raw).hexdigest()
    outer = zipfile.ZipFile(io.BytesIO(raw))
    names = sorted(n for n in outer.namelist() if n.startswith("profiles/"))
    q4 = []
    same = 0
    for n in names:
        data = outer.read(n)
        loose = try_dir / LOOSE_Q4 / n.split("/", 1)[1]
        same += loose.read_bytes() == data
        q4.append(q4_profile(n.split("/", 1)[1], data))
    loose_q4 = sorted(p.name for p in (try_dir / LOOSE_Q4).glob("*.json"))
    extra = [p for p in loose_q4 if "profiles/" + p not in names]
    loose_report4 = f"{same} of {len(names)} archive members are byte-identical to the loose files; loose files not in the archive: {', '.join(extra)}"
    nested_raw = outer.read("qutrit.pyz")
    nested_sha = hashlib.sha256(nested_raw).hexdigest()
    inner = zipfile.ZipFile(io.BytesIO(nested_raw))
    nnames = sorted(n for n in inner.namelist() if n.startswith("profiles/") and n.endswith(".json"))
    q3 = []
    same3 = 0
    for n in nnames:
        data = inner.read(n)
        loose = try_dir / LOOSE_Q3 / n.split("/", 1)[1]
        same3 += loose.exists() and loose.read_bytes() == data
        q3.append(q3_band(n.split("/", 1)[1], data))
    loose_report3 = f"{same3} of {len(nnames)} archive members are byte-identical to the loose files"
    q4.sort(key=lambda r: (r["ml"], r["mh"]))
    q3.sort(key=lambda r: (r["ml"], r["mh"]))
    for r in q4 + q3:
        bad = [k for k, ok in r["cond"].items() if not ok]
        assert not bad, (r["name"], bad)
    out.mkdir(parents=True, exist_ok=True)
    t4 = write_q4(q4, out / "ququart35-profiles.tex", archive_sha, loose_report4)
    t3 = write_q3(q3, out / "qutrit70-bands.tex", nested_sha, loose_report3)
    # Coverage of [0, 1] including endpoints.
    end4, chain4 = coverage([(r["ml"], r["mh"]) for r in q4], F(43, 100))
    end3, chain3 = coverage([(r["ml"], r["mh"]) for r in q3], F(27, 80))
    print("verify_transfer.pyz SHA-256", archive_sha)
    print("nested qutrit.pyz SHA-256", nested_sha)
    print("ququart loose copies:", loose_report4)
    print("qutrit loose copies:", loose_report3)
    print("ququart profiles (sorted by interval):")
    for k, r in enumerate(q4, 1):
        print(f"  Q{k} {r['name']} sha {r['sha']} [{r['ml']}, {r['mh']}] grid {len(r['P'])}x{len(r['S'])} "
              f"nodes {r['nodes']} cells {r['cells']} active {r['active']} pairs {r['pairs']} polys {r['polys']} "
              f"strategy {r['strategy']} beta {r['beta']} eta {r['eta']} spread {r['spread']} eigen {r['eigen']} "
              f"omega {r['omega']} global {r['glob']} mu {r['mu']} nu {r['nu']}")
    print("  total ququart cells", t4, "total pair polynomials", sum(r["polys"] for r in q4))
    print("  coverage chain from 43/100:", [(str(a), str(b)) for a, b, _ in chain4], "end", end4)
    print("7/10 bands (sorted by interval):")
    for k, r in enumerate(q3, 1):
        print(f"  B{k} {r['name']} sha {r['sha']} [{r['ml']}, {r['mh']}] grid {len(r['P'])}x{len(r['S'])} "
              f"nodes {r['nodes']} cells {r['cells']} active {r['active']} pairs {r['pairs']} polys {r['polys']} "
              f"polar {r['polar']} pad {r['pad']} mu {r['mu']} nu {r['nu']} unused {r['unused']}")
    print("  total 7/10 cells", t3, "total pair polynomials", sum(r["polys"] for r in q3))
    print("  coverage chain from 27/80:", [(str(a), str(b)) for a, b, _ in chain3], "end", end3)
    assert end4 >= 1 and end3 >= 1
    assert t4 == 661, t4
    print("OK")


if __name__ == "__main__":
    main()
