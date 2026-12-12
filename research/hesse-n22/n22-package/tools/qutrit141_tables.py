#!/usr/bin/env python3
"""Generate the profile table of the qutrit 141/200 section from the JSON data.

Standard library only.  Usage (assertions must stay enabled):

    python3 -ISB qutrit141_tables.py ARCHIVE.pyz LOOSE_PROFILE_DIR OUT.tex

ARCHIVE.pyz is free-mass-cover/recovery/conditional-pair/verify_conditional_pair.pyz
and LOOSE_PROFILE_DIR is free-mass-cover/recovery/conditional-pair/profiles.
The script

  * reads the ten profiles (middle/*.json, upper/*.json) from the archive,
  * checks byte equality with the loose copies that exist (the seven middle
    profiles),
  * recomputes from the JSON alone: SHA-256, interval, grids, multipliers,
    number of nodes, required cells, and the number of pair checks
    (polygon vertices for middle profiles, cubic corner polynomials for
    upper profiles); the polygon enumeration uses the archived function
    conditional.polygon, the cell enumeration is reimplemented here and
    compared with pairs.required_cells,
  * writes a LaTeX fragment with exact rationals.

Nothing is rounded.  Long arrays (node values) are referenced by JSON key and
by a SHA-256 of their canonical JSON serialisation.
"""
import hashlib
import json
import sys
import types
from fractions import Fraction as F
from itertools import product, combinations_with_replacement
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions.")

ARCH, LOOSE, OUT = sys.argv[1], Path(sys.argv[2]), sys.argv[3]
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


def own_required_cells(v, ml, P, S):
    """Cells (ip, js) whose p-interval [P_ip, P_ip+1] and s-interval can meet
    the a priori region lower(p) <= s <= upper(p) (evaluated at p = P_ip)."""
    out = []
    for ip in range(len(P) - 1):
        p = P[ip]
        up = (1 + 2 * v) / (1 - v + 3 * v * p)
        if p:
            up = min(up, ml + (1 - ml) / p)
        lo = (1 - v) / (v * (2 - 3 * p))
        for js in range(len(S) - 1):
            if S[js] <= up and S[js + 1] >= lo:
                out.append((ip, js))
    return out


def neighbourhood(P, S, node):
    i, a = node
    return P[max(0, i - 1)], S[max(0, a - 1)], S[min(len(S) - 1, a + 1)]


def count_middle(d):
    v, ml, mh = map(F, (d["v"], d["ml"], d["mh"]))
    P = list(map(F, d["P"]))
    S = list(map(F, d["S"]))
    alpha = (1 - v) / 3
    cells = own_required_cells(v, ml, P, S)
    assert cells == list(PR.required_cells(v, ml, P, S))
    active = sorted({(ip + i, js + j) for ip, js in cells for i, j in product(range(2), repeat=2)})
    nodes = {tuple(n) for n in d["nodes"]}
    assert set(active) <= nodes
    count, pairs, skipped = 0, 0, 0
    for n, m in combinations_with_replacement(active, 2):
        pl, sl, sh = neighbourhood(P, S, n)
        ul, tl, th = neighbourhood(P, S, m)
        c1 = 1 - 2 * alpha - alpha * tl / sh
        c2 = 1 - 2 * alpha - alpha * sl / th
        if min(c1, c2) < 0 or pl * sl + ul * tl + (1 - pl - ul) * ml > 1:
            skipped += 1
            continue
        xmax = min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul)) if pl and ul else F(1)
        count += len(CO.polygon(c1, c2, sl / th, tl / sh, v, xmax))
        pairs += 1
    return cells, active, pairs, skipped, count


def count_upper(d):
    v, ml, mh, P, S, table, mu, nu, pad = PV.decode(d)
    alpha = (1 - v) / 3
    cells = own_required_cells(v, ml, P, S)
    assert cells == list(PV.required_cells(v, ml, P, S))
    active = sorted({(ip + i, js + j) for ip, js in cells for i, j in product(range(2), repeat=2)})
    count, pairs, skipped = 0, 0, 0
    for n, m in combinations_with_replacement(active, 2):
        pl, sl, sh = neighbourhood(P, S, n)
        ul, tl, th = neighbourhood(P, S, m)
        cap1 = 1 - 2 * alpha - alpha * tl / sh
        cap2 = 1 - 2 * alpha - alpha * sl / th
        if min(cap1, cap2) < 0 or pl * sl + ul * tl + (1 - pl - ul) * ml > 1:
            skipped += 1
            continue
        xmax = min(F(1), (1 - 3 * pl) * (1 - 3 * ul) / (9 * pl * ul)) if pl and ul else F(1)
        cuts = sorted({F(0), xmax, min(xmax, 1 - cap1), min(xmax, 1 - cap2)})
        count += 4 * max(1, len(cuts) - 1)
        pairs += 1
    return cells, active, pairs, skipped, count


def tx(x):
    x = F(x)
    if x.denominator == 1:
        return str(x.numerator)
    return r"\tfrac{%d}{%d}" % (x.numerator, x.denominator)


def grid_desc(P):
    N = len(P) - 1
    if all(F(x) == F(j, 3 * N) for j, x in enumerate(P)):
        return r"$j/%d$, $0\le j\le %d$" % (3 * N, N)
    return ", ".join("$" + tx(x) + "$" for x in P)


def canon_hash(obj):
    return hashlib.sha256(json.dumps(obj, separators=(",", ":")).encode()).hexdigest()[:16]


rows = []
names = sorted(n for n in Z.namelist() if n.startswith(("middle/", "upper/")))
assert len(names) == 10
for name in names:
    raw = Z.read(name)
    d = json.loads(raw)
    sha = hashlib.sha256(raw).hexdigest()
    loose = LOOSE / Path(name).name
    if name.startswith("middle/"):
        assert loose.read_bytes() == raw, ("loose copy differs", name)
        same_loose = "yes"
        cells, active, pairs, skipped, count = count_middle(d)
        mu, nu, h = map(F, d["multipliers"])
        lam_pos = [(tuple(n), F(r[4], d["scale"])) for n, r in zip(d["nodes"], d["values"]) if r[4] > 0]
        assert all(r[4] >= 0 for r in d["values"]) and mu <= 0 and h >= 0
        extra = dict(mu=mu, nu=nu, h=h, lam=lam_pos, keys="nodes, values", arrays=canon_hash([d["nodes"], d["values"]]),
                     nvals=len(d["values"]))
        family = "middle"
    else:
        assert not loose.exists()
        same_loose = "no loose copy"
        cells, active, pairs, skipped, count = count_upper(d)
        sc = d["scale"]
        mu, nu = F(d["coefs"][-3], sc), F(d["coefs"][-2], sc)
        extra = dict(mu=mu, nu=nu, pad=F(d["pad"]), polar=F(d["polar"], sc), last=F(d["coefs"][-1], sc),
                     keys="nodes, coefs", arrays=canon_hash([d["nodes"], d["coefs"]]), nvals=len(d["coefs"]))
        assert mu <= 0 and extra["polar"] == 0
        family = "upper"
    v, ml, mh = F(d["v"]), F(d["ml"]), F(d["mh"])
    rows.append(dict(name=name, sha=sha, v=v, ml=ml, mh=mh, family=family, nodes=len(d["nodes"]),
                     cells=len(cells), active=len(active), pairs=pairs, skipped=skipped, count=count,
                     P=list(map(F, d["P"])), S=list(map(F, d["S"])), scale=d["scale"], loose=same_loose, **extra))
    print(name, sha, "cells", len(cells), "node pairs", pairs, "skipped", skipped, "checks", count, flush=True)

# coverage of [0,1] by [0,7/20] and the bands
end = F(7, 20)
for r in sorted(rows, key=lambda r: (r["ml"], r["mh"])):
    assert r["ml"] <= end
    end = max(end, r["mh"])
assert end == 1
print("coverage of [0,1] confirmed")

# index profiles in order of their intervals
rows.sort(key=lambda r: (r["ml"], r["mh"]))
L = []
L.append(r"% Generated by tools/qutrit141_tables.py from the JSON profiles -- do not edit by hand.")
L.append(r"\begin{table}[ht]\centering\scriptsize\setlength{\tabcolsep}{3pt}")
L.append(r"\caption{The ten profiles of the qutrit bound $v_3\ge 141/200$, all at $v=141/200$, in the archive")
L.append(r"\texttt{free-mass-cover/\allowbreak recovery/\allowbreak conditional-pair/\allowbreak verify\_conditional\_pair.pyz}.")
L.append(r"Members Q1--Q7 are \texttt{middle/<file>}, Q8--Q10 are \texttt{upper/<file>}. SHA-256 prefixes are those of the")
L.append(r"archive members. ``Checks'' counts polygon vertices (middle) or corner cubics (upper) over all non-excluded node pairs.}")
L.append(r"\label{tab:qutrit141-profiles}")
L.append(r"\begin{tabular}{|c|l|c|c|r|r|r|r|}\hline")
L.append(r"Id & file & SHA-256 (16 hex) & $[m_\ell,m_h]$ & nodes & cells & node pairs & checks \\ \hline")
for k, r in enumerate(rows, 1):
    r["id"] = "Q%d" % k
    fname = r["name"].split("/", 1)[1].replace("_", r"\_")
    L.append(r"%s & \texttt{%s} & \texttt{%s} & $[%s,%s]$ & %d & %d & %d & %d \\ \hline" % (
        r["id"], fname, r["sha"][:16], tx(r["ml"]), tx(r["mh"]),
        r["nodes"], r["cells"], r["pairs"], r["count"]))
L.append(r"\end{tabular}")
L.append(r"\end{table}")
L.append("")
L.append(r"{\scriptsize")
L.append(r"\begin{longtable}{|c|>{\raggedright\arraybackslash}p{0.86\textwidth}|}")
L.append(r"\caption{Exact grids and multipliers of the profiles of Table~\ref{tab:qutrit141-profiles}.")
L.append(r"Node values are integers over the scale $10^{10}$ under the listed JSON keys. The hash is the SHA-256 prefix of")
L.append(r"\texttt{json.dumps([nodes, values])} (middle) or \texttt{json.dumps([nodes, coefs])} (upper) with separators")
L.append(r"\texttt{(\",\",\":\")}.}\label{tab:qutrit141-grids}\\")
L.append(r"\hline Id & grids, multipliers and array keys \\ \hline\endfirsthead")
L.append(r"\hline Id & grids, multipliers and array keys (continued) \\ \hline\endhead")
L.append(r"\hline\endfoot")
for r in rows:
    S = r", \allowbreak ".join("$" + tx(x) + "$" for x in r["S"])
    if r["family"] == "middle":
        lam = "; ".join(r"$\lambda_{(%d,%d)}=%s$" % (n[0], n[1], tx(x)) for n, x in r["lam"]) or r"all $\lambda=0$"
        mult = r"$\mu=%s$, $\nu=%s$, $\eta=%s$. Positive $\lambda$: %s. Keys \texttt{nodes}, \texttt{values} (%d rows of 5); hash \texttt{%s}." % (
            tx(r["mu"]), tx(r["nu"]), tx(r["h"]), lam, r["nvals"], r["arrays"])
    else:
        mult = r"$\mu=%s$, $\nu=%s$, $\mathrm{pad}=%s$, $\pi=%s$; last (unread) entry of \texttt{coefs}: $%s$. Keys \texttt{nodes}, \texttt{coefs} (%d integers); hash \texttt{%s}." % (
            tx(r["mu"]), tx(r["nu"]), tx(r["pad"]), tx(r["polar"]), tx(r["last"]), r["nvals"], r["arrays"])
    L.append(r"%s & $P$: %s.\newline $S$: %s.\newline %s \\ \hline" % (r["id"], grid_desc(r["P"]), S, mult))
L.append(r"\end{longtable}")
L.append(r"}")
L.append("")
L.append(r"\noindent\emph{Conventions for Tables~\ref{tab:qutrit141-profiles} and~\ref{tab:qutrit141-grids}.}")
L.append(r"All profiles have $v=141/200$ and node scale $10^{10}$. A node $(i,j)$ has coordinates $(P_i,S_j)$.")
L.append(r"A cell $(i_p,j_s)$ is $[P_{i_p},P_{i_p+1}]\times[S_{j_s},S_{j_s+1}]$, parametrised by")
L.append(r"$p=(1-\theta)P_{i_p}+\theta P_{i_p+1}$, $s=(1-\varphi)S_{j_s}+\varphi S_{j_s+1}$, $(\theta,\varphi)\in[0,1]^2$.")
L.append(r"Middle profiles (Q1--Q7) store five values $(\Phi_0,\Phi_x,\Phi_y,\Phi_s,\lambda)$ per node and the multipliers $(\mu,\nu,\eta)$ in this order;")
L.append(r"signs: $\mu\le0$, $\eta\ge0$, $\lambda\ge0$, $\nu$ free. Upper profiles (Q8--Q10) store four values $(\Phi_0,\Phi_x,\Phi_y,\Phi_s)$ per node")
L.append(r"in \texttt{coefs}, followed by $\mu$, $\nu$ and one further number that the checker does not read;")
L.append(r"the checker uses $\Phi_0-\mathrm{pad}$ in place of $\Phi_0$; signs: $\mu\le0$, $\pi\ge0$, $\nu$ free. The pair checks of middle")
L.append(r"profiles substitute $u=\sqrt{1-x}$ on an outward rational enclosure with grid $10^{-9}$; those of upper profiles")
L.append(r"work in $x$ directly. Loose copies in \texttt{free-mass-cover/\allowbreak recovery/\allowbreak conditional-pair/\allowbreak profiles/} exist for")
L.append(r"Q1--Q7 and are byte-identical to the archive members; Q8--Q10 are byte-identical to the members \texttt{profiles/<file>} of")
L.append(r"\texttt{free-mass-cover/\allowbreak ladder/\allowbreak normalized-polar/\allowbreak verify\_polar\_extension.pyz}.")
Path(OUT).write_text("\n".join(L) + "\n")
print("wrote", OUT)
for r in rows:
    print(r["id"], r["name"], r["sha"])
