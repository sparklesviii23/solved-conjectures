#!/usr/bin/env python3
"""Computational checks for proof.md (ALGEBRA-58).

S = K[x_1..x_n], J = J_{n,m} = (u_i = x_i x_{i+1} ... x_{i+m-1} : i in Z_n), n > m >= 2,
d = gcd(n, m).  Claim: depth(S/J^t) >= d - 1 for all t >= 1, via normality of J.

Part 1  Step 1 of proof.md: for random (n, m, t, v), real feasibility of
        {lambda >= 0, sum lambda = t, coverage(lambda) <= v}  (scipy linprog)
        versus integer feasibility of the difference-constraint system of proof.md,
        solved by Bellman-Ford in exact integers.  Must agree; the Bellman-Ford
        lambda must be a valid certificate.  For small (n, t) the integer answer is
        also checked against brute force over all compositions of t.
        Negative control: edge ideal of two disjoint triangles (not normal), where
        LP and brute force must disagree for some v.
Part 2  Step 4: rank over Q of the n x n circulant 0/1 matrix equals n - d + 1,
        3 <= n <= 60, 2 <= m < n (exact fraction-free elimination over Z).
Part 3  Normality, two independent ways, n <= 7, t <= 3:
        (a) Singular reesclos.lib normalI(J, 3), compared with J^t;
        (b) exact Newton-polyhedron (convex hull) test on the box {0..t}^n.
        Negative control: (x(1)^2, x(2)^2) and the two-triangle ideal in Singular.
Part 4  depth(S/J^t) in Singular (char 0) via a minimal free resolution and
        Auslander-Buchsbaum, n <= 10, t <= 4, plus larger n with d >= 3; checked
        >= d - 1.  Cross-checked with homolog.lib depth() on small cases and in char 2.

Environment: SINGULAR (default "Singular"), SEED, NTRIALS, SING_TIMEOUT, BIG_TIMEOUT.
"""
import os, sys, time, random, subprocess, tempfile, itertools
from math import gcd, ceil, floor
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog

SINGULAR = os.environ.get("SINGULAR", "Singular")
SEED = int(os.environ.get("SEED", "20261223"))
NTRIALS = int(os.environ.get("NTRIALS", "6000"))
SING_TIMEOUT = int(os.environ.get("SING_TIMEOUT", "150"))
BIG_TIMEOUT = int(os.environ.get("BIG_TIMEOUT", "240"))

SUMMARY = []


def out(*a):
    print(*a, flush=True)


def record(name, ok, detail=""):
    SUMMARY.append((name, ok, detail))
    out(f"[{'PASS' if ok else 'FAIL'}] {name} {detail}")


# ---------------------------------------------------------------- common
def coverage_matrix(n, m):
    """M[p][i] = 1 iff position p lies in the cyclic interval {i, ..., i+m-1} (0-based)."""
    M = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(m):
            M[(i + j) % n, i] = 1
    return M


def lp_feasible(M, t, v):
    n = M.shape[1]
    res = linprog(np.zeros(n), A_ub=M, b_ub=np.asarray(v, float),
                  A_eq=np.ones((1, n)), b_eq=[t], bounds=[(0, None)] * n, method="highs")
    if res.status == 0:
        return True, res.x
    if res.status == 2:
        return False, None
    raise RuntimeError(f"linprog status {res.status}: {res.message}")


def bellman_ford_lambda(n, m, t, v):
    """Difference constraints of proof.md Step 1 on S_0..S_n (1-based positions p).

    S_{k-1} - S_k <= 0, S_n - S_0 <= t, S_0 - S_n <= -t,
    S_p - S_{p-m} <= v_p (m <= p <= n), S_p - S_{n-m+p} <= v_p - t (1 <= p < m).
    Constraint S_a - S_b <= w is the edge b -> a of weight w.  Returns integer lambda or None.
    """
    edges = []
    add = lambda a, b, w: edges.append((b, a, w))
    for k in range(1, n + 1):
        add(k - 1, k, 0)
    add(n, 0, t)
    add(0, n, -t)
    for p in range(1, n + 1):
        vp = int(v[p - 1])
        if p >= m:
            add(p, p - m, vp)
        else:
            add(p, n - m + p, vp - t)
    dist = [0] * (n + 1)  # virtual source with 0-weight edges to every node
    for _ in range(n + 2):
        changed = False
        for (b, a, w) in edges:
            if dist[b] + w < dist[a]:
                dist[a] = dist[b] + w
                changed = True
        if not changed:
            break
    else:
        return None
    if changed:
        return None  # negative cycle
    S = [s - dist[0] for s in dist]
    return [S[k] - S[k - 1] for k in range(1, n + 1)]


def compositions(t, n):
    """All integer vectors lambda >= 0 of length n with sum t."""
    for c in itertools.combinations(range(t + n - 1), n - 1):
        prev, lam = -1, []
        for x in c:
            lam.append(x - prev - 1)
            prev = x
        lam.append(t + n - 2 - prev)
        yield lam


def comp_coverages(M, t):
    lams = np.array(list(compositions(t, M.shape[1])), dtype=int)
    return lams @ M.T  # rows: coverage vectors of all integer lambda


def run_singular(code, timeout):
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as f:
        f.write(code)
        path = f.name
    t0 = time.time()
    try:
        r = subprocess.run([SINGULAR, "-q", path], capture_output=True, text=True, timeout=timeout)
        return r.stdout, time.time() - t0, False
    except subprocess.TimeoutExpired as e:
        so = e.stdout.decode() if isinstance(e.stdout, bytes) else (e.stdout or "")
        return so, time.time() - t0, True
    finally:
        os.unlink(path)


def gens_J(n, m):
    return ",".join("*".join(f"x({(s + i) % n + 1})" for i in range(m)) for s in range(n))


# ---------------------------------------------------------------- part 1
def part1():
    out("\n=== Part 1: Step 1, LP feasibility vs Bellman-Ford integer feasibility ===")
    rng = random.Random(SEED)
    nprng = np.random.default_rng(SEED)
    stats = dict(trials=0, feas=0, infeas=0, mismatch=0, badcert=0, brute=0, brute_mis=0)
    kinds = {}
    mismatches = []
    for trial in range(NTRIALS):
        n = rng.randint(3, 14)
        m = rng.randint(2, n - 1)
        t = rng.randint(1, 7)
        M = coverage_matrix(n, m)
        kind = rng.choice(["ceil", "ceil-e", "floor", "floor+rand", "uniform", "ceil-2e", "vertex"])
        if kind == "uniform":
            v = [rng.randint(0, t) for _ in range(n)]
        else:
            if kind == "vertex":  # fractional lambda supported on few intervals, denominators 2..5
                q = rng.randint(2, 5)
                lam = np.zeros(n)
                for _ in range(t * q):
                    lam[rng.randrange(n)] += 1.0 / q
            else:
                lam = nprng.dirichlet(np.ones(n) * rng.choice([0.2, 1.0, 5.0])) * t
            cov = M @ lam
            if kind in ("ceil", "vertex"):
                v = [ceil(c - 1e-9) for c in cov]
            elif kind == "ceil-e":
                v = [ceil(c - 1e-9) for c in cov]
                v[rng.randrange(n)] -= 1
            elif kind == "ceil-2e":
                v = [ceil(c - 1e-9) for c in cov]
                for _ in range(2):
                    v[rng.randrange(n)] -= 1
            elif kind == "floor":
                v = [floor(c + 1e-9) for c in cov]
            else:
                v = [floor(c + 1e-9) + rng.randint(0, 1) for c in cov]
            v = [max(0, x) for x in v]
        real, _ = lp_feasible(M, t, v)
        lamZ = bellman_ford_lambda(n, m, t, v)
        integ = lamZ is not None
        stats["trials"] += 1
        stats["feas" if integ else "infeas"] += 1
        kinds.setdefault(kind, [0, 0])[0 if integ else 1] += 1
        if real != integ:
            stats["mismatch"] += 1
            mismatches.append((n, m, t, v, real, integ))
        if integ:
            ok = (all(x >= 0 for x in lamZ) and sum(lamZ) == t
                  and all(int(c) <= int(vv) for c, vv in zip(M @ np.array(lamZ, dtype=np.int64), v)))
            if not ok:
                stats["badcert"] += 1
        # exact brute force over integer lambda for small cases
        if n <= 9 and t <= 4:
            stats["brute"] += 1
            C = comp_coverages(M, t)
            bf = bool(np.any(np.all(C <= np.array(v), axis=1)))
            if bf != integ:
                stats["brute_mis"] += 1
    out(f"trials={stats['trials']} integer-feasible={stats['feas']} infeasible={stats['infeas']}")
    out("by kind [feasible, infeasible]: " + ", ".join(f"{k}={v}" for k, v in sorted(kinds.items())))
    out(f"LP/BF mismatches={stats['mismatch']}  invalid BF certificates={stats['badcert']}  "
        f"brute-force checked={stats['brute']}  brute/BF mismatches={stats['brute_mis']}")
    for mm in mismatches[:10]:
        out("  mismatch:", mm)
    record("P1 LP == Bellman-Ford", stats["mismatch"] == 0, f"({stats['trials']} trials)")
    record("P1 BF certificates valid", stats["badcert"] == 0)
    record("P1 BF == brute force (n<=9,t<=4)", stats["brute_mis"] == 0, f"({stats['brute']} cases)")

    # exhaustive small sweep: all v in {0..t}^n, n <= 6, t <= 3
    cnt = mis = 0
    for n in range(3, 7):
        for m in range(2, n):
            M = coverage_matrix(n, m)
            for t in range(1, 4):
                C = comp_coverages(M, t)
                for v in itertools.product(range(t + 1), repeat=n):
                    lamZ = bellman_ford_lambda(n, m, t, v)
                    bf = bool(np.any(np.all(C <= np.array(v), axis=1)))
                    real, _ = lp_feasible(M, t, v) if not bf else (True, None)
                    cnt += 1
                    if (lamZ is not None) != bf or real != bf:
                        mis += 1
    record("P1 exhaustive v in {0..t}^n, n<=6, t<=3: LP == BF == brute", mis == 0, f"({cnt} vectors)")

    # negative control: two disjoint triangles, edge ideal (not normal)
    A = np.array([[1, 1, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [1, 0, 1, 0, 0, 0],
                  [0, 0, 0, 1, 1, 0], [0, 0, 0, 0, 1, 1], [0, 0, 0, 1, 0, 1]]).T
    v = [1] * 6
    real, _ = lp_feasible(A, 3, v)
    C = comp_coverages(A, 3)
    bf = bool(np.any(np.all(C <= np.array(v), axis=1)))
    record("P1 negative control (2 triangles, t=3, v=1): LP feasible, integer infeasible",
           real and not bf, f"(LP={real}, integer={bf})")


# ---------------------------------------------------------------- part 2
def rank_Q(rows):
    """Exact rank over Q by fraction-free (Bareiss) elimination on integer rows."""
    A = [list(r) for r in rows]
    nr, nc = len(A), len(A[0])
    r, prev = 0, 1
    for c in range(nc):
        piv = next((i for i in range(r, nr) if A[i][c] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, nr):
            for j in range(c + 1, nc):
                q, rem = divmod(A[i][j] * A[r][c] - A[i][c] * A[r][j], prev)
                assert rem == 0, "Bareiss division not exact"
                A[i][j] = q
            A[i][c] = 0
        prev = A[r][c]
        r += 1
        if r == nr:
            break
    return r


def rank_mod_p(rows, p=2**61 - 1):
    A = [[x % p for x in r] for r in rows]
    nr, nc, r = len(A), len(A[0]), 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if A[i][c]), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        for i in range(r + 1, nr):
            f = A[i][c] * inv % p
            if f:
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[r])]
        r += 1
    return r


def part2():
    out("\n=== Part 2: Step 4, rank of circulant = n - d + 1 ===")
    bad, cnt = [], 0
    t0 = time.time()
    for n in range(3, 61):
        for m in range(2, n):
            rows = [[1 if (j - i) % n < m else 0 for j in range(n)] for i in range(n)]
            rk = rank_Q(rows)
            d = gcd(n, m)
            # independent certificate: rank_p <= rank_Q (lower bound), and d-1 explicit
            # independent null vectors x^(r)_j = [j = r mod d] - [j = r+1 mod d] (upper bound)
            lo = rank_mod_p(rows)
            nulls = [[(1 if j % d == r else 0) - (1 if j % d == r + 1 else 0) for j in range(n)]
                     for r in range(d - 1)]
            null_ok = all(sum(a * b for a, b in zip(row, x)) == 0 for x in nulls for row in rows)
            null_ok = null_ok and (d == 1 or rank_Q(nulls) == d - 1)
            cnt += 1
            if rk != n - d + 1 or lo != n - d + 1 or not null_ok:
                bad.append((n, m, rk, lo, null_ok))
    out(f"{cnt} pairs, {time.time() - t0:.1f}s, failures: {bad[:10]}")
    # sanity of the rank routine on a known singular matrix
    ok_sanity = rank_Q([[1, 2, 3], [2, 4, 6], [1, 0, 1]]) == 2 and rank_Q([[2, 0], [0, 3]]) == 2
    record("P2 rank_Q(circulant) == n-d+1 (Bareiss; and mod-p rank + d-1 null vectors), 3<=n<=60", not bad and ok_sanity, f"({cnt} pairs)")


# ---------------------------------------------------------------- part 3
def closure_witnesses(M, t):
    """Maximal non-members v of the monomial ideal generated by x^{M lambda} (lambda integer,
    sum t) in the box {0..t}^n that lie in t*conv(columns of M) + R^n_{>=0} (LP-feasible)."""
    n = M.shape[0]
    C = comp_coverages(M, t)
    box = np.array(list(itertools.product(range(t + 1), repeat=n)), dtype=int)
    mem = np.zeros(len(box), dtype=bool)
    for i in range(0, len(box), 4096):
        blk = box[i:i + 4096]
        mem[i:i + 4096] = np.any(np.all(C[None, :, :] <= blk[:, None, :], axis=2), axis=1)
    idx = {tuple(b): j for j, b in enumerate(box)}
    wit, lps = [], 0
    for j in np.nonzero(~mem)[0]:
        v = box[j]
        maximal = True
        for p in range(n):
            if v[p] < t:
                w = v.copy(); w[p] += 1
                if not mem[idx[tuple(w)]]:
                    maximal = False
                    break
        if not maximal:
            continue
        lps += 1
        if lp_feasible(M, t, v)[0]:
            wit.append(tuple(int(x) for x in v))
    return wit, lps


def part3():
    out("\n=== Part 3: normality, n <= 7, t <= 3 ===")
    # (a) Singular normalI
    sing_res, skipped = [], []
    for n in range(3, 8):
        for m in range(2, n):
            code = f'''LIB "reesclos.lib";
ring r=0,(x(1..{n})),dp;
ideal J={gens_J(n, m)};
list L=normalI(J,3);
int k;
for(k=1;k<=size(L);k++){{ print("NC "+string(k)+" "+string(size(reduce(L[k],std(J^k))))+" "+string(size(reduce(J^k,std(L[k]))))); }}
quit;
'''
            so, dt, to = run_singular(code, SING_TIMEOUT)
            lines = [l.split() for l in so.splitlines() if l.startswith("NC ")]
            if to or len(lines) < 3:
                skipped.append((n, m, "timeout" if to else "incomplete", round(dt, 1)))
                out(f"  Singular normalI n={n} m={m}: {'TIMEOUT' if to else 'incomplete output'} ({dt:.1f}s)")
                continue
            for _, k, a, b in lines:
                sing_res.append((n, m, int(k), a == "0" and b == "0"))
            out(f"  Singular normalI n={n} m={m}: closure(J^t)==J^t for t=1..3: "
                f"{[l[2] == '0' and l[3] == '0' for l in lines]} ({dt:.1f}s)")
    record("P3a Singular normalI: closure(J^t)==J^t", all(x[3] for x in sing_res) and sing_res,
           f"({len(sing_res)} (n,m,t) checked, {len(skipped)} (n,m) skipped: {skipped})")

    # negative controls in Singular
    code = '''LIB "reesclos.lib";
ring r=0,(x(1..2)),dp;
ideal I=x(1)^2,x(2)^2;
list L=normalI(I,1);
print("CTRL1 "+string(size(reduce(L[1],std(I)))));
ring s=0,(x(1..6)),dp;
ideal I=x(1)*x(2),x(2)*x(3),x(1)*x(3),x(4)*x(5),x(5)*x(6),x(4)*x(6);
list L=normalI(I,3);
print("CTRL2 "+string(size(reduce(L[3],std(I^3)))));
quit;
'''
    so, dt, to = run_singular(code, SING_TIMEOUT)
    c1 = [l.split()[1] for l in so.splitlines() if l.startswith("CTRL1")]
    c2 = [l.split()[1] for l in so.splitlines() if l.startswith("CTRL2")]
    record("P3a negative controls detected as non-normal ((x1^2,x2^2); two triangles t=3)",
           bool(c1) and c1[0] != "0" and bool(c2) and c2[0] != "0", f"(CTRL1={c1}, CTRL2={c2}, {dt:.1f}s)")

    # (b) exact Newton-polyhedron test.  Closure(J^t) = monomials x^v, v in t*conv(a_i) + R^n_{>=0}.
    # Every minimal generator of the closure lies in the box {0..t}^n (truncating v at t keeps it
    # in the polyhedron, and J^t membership of the truncation implies that of v), and the polyhedron
    # is up-closed, so it suffices that every maximal non-member of J^t in the box is LP-infeasible.
    total, bad, lps = 0, [], 0
    for n in range(3, 8):
        for m in range(2, n):
            M = coverage_matrix(n, m)
            for t in range(1, 4):
                w, k = closure_witnesses(M, t)
                lps += k
                bad += [(n, m, t, x) for x in w]
                total += 1
    out(f"  convex-hull test: {total} (n,m,t), {lps} maximal non-members LP-tested, witnesses: {bad[:5]}")
    record("P3b Newton-polyhedron test: closure(J^t)==J^t, n<=7, t<=3", not bad, f"({total} cases)")
    A = np.array([[1, 1, 0, 0, 0, 0], [0, 1, 1, 0, 0, 0], [1, 0, 1, 0, 0, 0],
                  [0, 0, 0, 1, 1, 0], [0, 0, 0, 0, 1, 1], [0, 0, 0, 1, 0, 1]]).T
    w, _ = closure_witnesses(A, 3)
    record("P3b negative control: two triangles t=3 has closure witnesses", len(w) > 0,
           f"({len(w)} maximal witnesses, e.g. {w[:2]})")


# ---------------------------------------------------------------- part 4
def depth_code(n, m, ts, char, homolog=False):
    body = []
    for t in ts:
        body.append(f'I=J^{t}; L=mres(I,0); pd=0; for(k=1;k<=size(L);k++){{ if(size(L[k])>0){{pd=k;}} }} '
                    f'print("DEP {t} "+string({n}-pd));')
        if homolog:
            body.append(f'print("HOM {t} "+string(depth(module(I))));')
    return (('LIB "homolog.lib";\n' if homolog else "") +
            f"ring r={char},(x(1..{n})),dp;\nideal J={gens_J(n, m)};\nideal I; resolution L; int k; int pd;\n"
            + "\n".join(body) + "\nquit;\n")


def run_depth(n, m, ts, char, timeout, homolog=False):
    so, dt, to = run_singular(depth_code(n, m, ts, char, homolog), timeout)
    dep = {int(l.split()[1]): int(l.split()[2]) for l in so.splitlines() if l.startswith("DEP ")}
    hom = {int(l.split()[1]): int(l.split()[2]) for l in so.splitlines() if l.startswith("HOM ")}
    return dep, hom, dt, to


def part4():
    out("\n=== Part 4: depth(S/J^t) >= d-1 in Singular ===")
    # sanity: depth S/(x1) = n-1 and depth S/(x1x2, x1x3) = n-2 in n = 5 variables
    code = '''ring r=0,(x(1..5)),dp; ideal I; resolution L; int k; int pd;
I=x(1); L=mres(I,0); pd=0; for(k=1;k<=size(L);k++){ if(size(L[k])>0){pd=k;} } print("S1 "+string(5-pd));
I=x(1)*x(2),x(1)*x(3); L=mres(I,0); pd=0; for(k=1;k<=size(L);k++){ if(size(L[k])>0){pd=k;} } print("S2 "+string(5-pd));
I=maxideal(1); L=mres(I,0); pd=0; for(k=1;k<=size(L);k++){ if(size(L[k])>0){pd=k;} } print("S3 "+string(5-pd));
quit;
'''
    so, _, _ = run_singular(code, 60)
    vals = [l.split()[1] for l in so.splitlines() if l[:1] == "S" and l[1:2].isdigit()]
    record("P4 depth routine sanity (S/(x1)=4, S/(x1x2,x1x3)=3, S/m=0)", vals == ["4", "3", "0"], f"({vals})")

    fails, timeouts, rows, cross_bad, char2_bad = [], [], [], [], []
    out("n m d t depth bound status   (char 0)")
    for n in range(3, 11):
        for m in range(2, n):
            d = gcd(n, m)
            dep, hom, dt, to = run_depth(n, m, [1, 2, 3, 4], 0, SING_TIMEOUT, homolog=(n <= 7))
            for t in range(1, 5):
                if t not in dep:
                    timeouts.append((n, m, t)); out(n, m, d, t, "TIMEOUT/skipped"); continue
                st = "OK" if dep[t] >= d - 1 else "FAIL"
                if st == "FAIL":
                    fails.append((n, m, t, dep[t]))
                tag = " (=d-1)" if dep[t] == d - 1 else ""
                out(n, m, d, t, dep[t], d - 1, st + tag)
                rows.append((n, m, t, dep[t]))
                if t in hom and hom[t] != dep[t]:
                    cross_bad.append((n, m, t, dep[t], hom[t]))
            if n <= 8:
                dep2, _, _, _ = run_depth(n, m, [1, 2, 3], 2, SING_TIMEOUT)
                for t, dv in dep2.items():
                    if dv != dep.get(t, dv):
                        char2_bad.append((n, m, t, dep.get(t), dv))
    record("P4 depth >= d-1, 3<=n<=10, t<=4 (char 0)", not fails and rows,
           f"({len(rows)} cases, {len(timeouts)} skipped: {timeouts})")
    record("P4 cross-check homolog.lib depth == n - pd (n<=7)", not cross_bad, f"({cross_bad[:5]})")
    record("P4 char 2 depth == char 0 depth (n<=8, t<=3)", not char2_bad, f"({char2_bad[:5]})")

    out("larger cases with d >= 3 (char 0, t increasing until timeout):")
    big_fail, big_rows, big_skip = [], [], []
    for (n, m) in [(12, 3), (12, 4), (12, 6), (12, 9), (14, 7), (15, 5), (15, 3), (16, 4), (18, 6)]:
        d = gcd(n, m)
        for t in range(1, 5):
            dep, _, dt, to = run_depth(n, m, [t], 0, BIG_TIMEOUT)
            if t not in dep:
                big_skip.append((n, m, t)); out(n, m, d, t, f"TIMEOUT ({dt:.0f}s), larger t skipped"); break
            st = "OK" if dep[t] >= d - 1 else "FAIL"
            if st == "FAIL":
                big_fail.append((n, m, t, dep[t]))
            out(n, m, d, t, dep[t], d - 1, st + (" (=d-1)" if dep[t] == d - 1 else ""), f"{dt:.1f}s")
            big_rows.append((n, m, t))
    record("P4 depth >= d-1, larger n with d >= 3", not big_fail and big_rows,
           f"({len(big_rows)} cases; skipped from: {big_skip})")


if __name__ == "__main__":
    which = sys.argv[1:] or ["1", "2", "3", "4"]
    T0 = time.time()
    out(f"verify.py  seed={SEED} ntrials={NTRIALS} singular={SINGULAR} python={sys.version.split()[0]}")
    for w in which:
        {"1": part1, "2": part2, "3": part3, "4": part4}[w]()
    out("\n=== SUMMARY ===")
    for name, ok, detail in SUMMARY:
        out(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    out(f"total time {time.time() - T0:.0f}s; overall {'PASS' if all(o for _, o, _ in SUMMARY) else 'FAIL'}")
    sys.exit(0 if all(o for _, o, _ in SUMMARY) else 1)
