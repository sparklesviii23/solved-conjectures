"""EXACT standalone verifier: the (kappa*, min D_T) four-ray extraction rule is obstructed by Hesse.
(python3 -IS, standard library only; adapted from ../qutrit-four-ray-bridge/verify_bridge.py)

Additional claims beyond (H), (A), (F) of the bridge verifier:
 (DH) every Hesse four-subset F has min_T D_T(F) <= 3/8, D_T = |det[q_i,q_j,q_k]|^2 / prod |q|^2 (exact);
 (DF) the failing set F' has every D_T(F') >= minD_claim >= 3/8 (exact), kappa*(F') <= kappa_claim < CLAIM_H,
      and its four-label lock fails at v = 3/4 (exact separating costs, as in the bridge).
 Consequence: for every Hesse quartet F (and every quartet of each admissible Hesse seven-subset),
      minD(F) <= 3/8 <= minD(F')  and  kappa*(F) >= CLAIM_H > kappa*(F').
 Any rule "lock F whenever kappa*(F) <= K(minD(F))" with K nondecreasing that accepts some Hesse quartet
 also accepts F', which does not lock.  So no (kappa*, min D_T) four-ray rule extracts from Hesse.

Original bridge docstring follows.

All arithmetic is in the field Q(w), w = exp(2 pi i/3), which is dense in C.  A number is a pair (a, b) of
Fractions meaning a + b w;  w^2 = -1 - w,  conj(a + b w) = (a - b) - b w;  a + b w is real iff b = 0.
Rays need not be normalised:  P_q = q q^* / (q^* q).

Claims checked (all at visibility v = 3/4, i.e. tau = (1 - v)/3 = 1/12):

 (H) Hesse lower bound.  For each of the 126 four-subsets F of the Hesse SIC rays (built here, not read),
     PSD X = sum x x^*, Y = sum y y^* with q^* X q <= s q^* Y q for every q in F (s chosen exactly) give
       kappa*(F) >= tr(sX)/tr(Y) >= CLAIM_H.
     Proof: for w >= 0, S = sum w_i P_i:  lmin(S) tr(sX) <= tr(sX S) <= tr(Y S) <= lmax(S) tr(Y).
 (A) Hesse minus any two rays is admissible: equal weights give (3/2) I <= S <= 3 I, so kappa* <= 2.
     (Checked exactly for all 36 deletions by principal minors.)
 (F) A four-ray set F0 (exact rays) with
       lo I < sum_i w_i P_i < hi I,  so kappa*(F0) <= hi/lo  (strict, by positive LDL pivots),
     whose four-label lock FAILS at v = 3/4: costs Y_i = K_i Z_i K_i, K_i = (q_i^*q_i) I - q_i q_i^*,
     Z_i = sum g g^* (PSD, supported on q_i^perp), s_i = tr Y_i, and for each of the 20 label multisets
     m = (l1 <= l2 <= l3) a Hermitian H_m and reals eta_{m,a} with
       Y_{l_a} - H_m - eta_{m,a} I > 0   and   tr H_m + sum_a eta_{m,a} > sum_a s_{l_a}/12.
     Then every labelled orthonormal basis has  sum_a u_a^* Y_{l_a} u_a >= tr H + sum eta > sum s/12,
     i.e. strictly negative payoff  Phi = sum_a [s_{l_a}/12 - u_a^* Y_{l_a} u_a].  A four-label lock
     (mixture N with K_i N_i K_i <= tau tr(N_i) K_i) would give a basis with Phi >= 0.  Contradiction.

Run:  (cd /tmp && python3 -IS /abs/path/verify_bridge.py)            -> checks + 8 injected mutations
"""
import json, os, sys, copy
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "curve_certificates.json")


# ------------------------------------------------------------------ Q(w) arithmetic
def num(s):
    if isinstance(s, (list, tuple)):
        return (Fr(s[0]), Fr(s[1]))
    return (Fr(s), Fr(0))


Z0, ONE = (Fr(0), Fr(0)), (Fr(1), Fr(0))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def mul(x, y):
    a, b = x; c, d = y
    return (a * c - b * d, a * d + b * c - b * d)
def cj(x): return (x[0] - x[1], -x[1])
def sc(f, x): return (f * x[0], f * x[1])
def real(x):
    if x[1] != 0:
        raise AssertionError("expected a real element of Q(w)")
    return x[0]


def vec(v): return [num(e) for e in v]
def inner(u, v):  # u^* v
    s = Z0
    for a, b in zip(u, v): s = add(s, mul(cj(a), b))
    return s
def outer(u):     # u u^*
    return [[mul(a, cj(b)) for b in u] for a in u]
def madd(A, B): return [[add(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def mscale(f, A): return [[sc(f, a) for a in r] for r in A]
def mmul(A, B): return [[ (lambda i, j: _dot(A, B, i, j))(i, j) for j in range(3)] for i in range(3)]
def _dot(A, B, i, j):
    s = Z0
    for k in range(3): s = add(s, mul(A[i][k], B[k][j]))
    return s
def eye(f=Fr(1)): return [[(f, Fr(0)) if i == j else Z0 for j in range(3)] for i in range(3)]
def zero(): return [[Z0] * 3 for _ in range(3)]
def tr(A): return real(add(add(A[0][0], A[1][1]), A[2][2]))
def quad(q, A):   # q^* A q, real for Hermitian A
    Aq = [_rowdot(A[i], q) for i in range(3)]
    return real(inner(q, Aq))
def _rowdot(r, q):
    s = Z0
    for a, b in zip(r, q): s = add(s, mul(a, b))
    return s
def hermitian(A):
    return all(A[i][j] == cj(A[j][i]) for i in range(3) for j in range(3))


def pos_def(A):
    """Strict positivity of a Hermitian matrix by exact LDL pivots."""
    assert hermitian(A)
    M = [row[:] for row in A]; n = len(M)
    for k in range(n):
        p = real(M[k][k])
        if p <= 0:
            return False
        for i in range(k + 1, n):
            f = sc(1 / p, M[i][k])
            for j in range(k + 1, n):
                M[i][j] = sub(M[i][j], mul(f, M[k][j]))
    return True


def det(A, idx):
    if len(idx) == 1: return A[idx[0]][idx[0]]
    if len(idx) == 2:
        i, j = idx; return sub(mul(A[i][i], A[j][j]), mul(A[i][j], A[j][i]))
    i, j, k = idx
    t = mul(A[i][i], sub(mul(A[j][j], A[k][k]), mul(A[j][k], A[k][j])))
    t = sub(t, mul(A[i][j], sub(mul(A[j][i], A[k][k]), mul(A[j][k], A[k][i]))))
    return add(t, mul(A[i][k], sub(mul(A[j][i], A[k][j]), mul(A[j][j], A[k][i]))))


def psd(A):
    """Non-strict positivity: every principal minor is >= 0 (exact criterion for Hermitian matrices)."""
    assert hermitian(A)
    return all(real(det(A, list(c))) >= 0 for r in (1, 2, 3) for c in combinations(range(3), r))


def proj_scaled(q):  # (q^*q) P_q = q q^*
    return outer(q)


def frame(rays, w):
    """S = sum w_i P_i exactly."""
    S = zero()
    for q, wi in zip(rays, w):
        S = madd(S, mscale(wi / real(inner(q, q)), outer(q)))
    return S


# ------------------------------------------------------------------ Hesse rays in Z[w]
def wpow(k): return [(Fr(1), Fr(0)), (Fr(0), Fr(1)), (Fr(-1), Fr(-1))][k % 3]
def hesse_rays():
    out = []
    for a in range(3):
        for b in range(3):
            v = [Z0, wpow(b), sc(Fr(-1), wpow(2 * b))]          # Z^b f,  f = (0, 1, -1)
            for _ in range(a):
                v = [v[2], v[0], v[1]]                             # X: (v0,v1,v2) -> (v2,v0,v1)
            out.append(v)
    return out


# ------------------------------------------------------------------ checks
def check_hesse(C):
    claim = Fr(C["claim"]); H = hesse_rays()
    seen = set()
    worst = None
    for rec in C["subsets"]:
        F = tuple(rec["F"]); assert F not in seen and len(set(F)) == 4 and all(0 <= i < 9 for i in F)
        seen.add(F)
        X = zero(); Y = zero()
        for x in rec["x"]: X = madd(X, outer(vec(x)))
        for y in rec["y"]: Y = madd(Y, outer(vec(y)))
        s = None
        for i in F:
            qx, qy = quad(H[i], X), quad(H[i], Y)
            assert qy > 0, "dual Y must be positive on every ray"
            r = qy / qx if qx > 0 else None
            if r is not None: s = r if s is None else min(s, r)
        assert s is not None, "X vanishes on every ray"
        bound = s * tr(X) / tr(Y)
        assert bound >= claim, f"Hesse subset {F}: bound {float(bound)} < claim"
        worst = bound if worst is None else min(worst, bound)
    assert seen == set(combinations(range(9), 4)), "not all 126 Hesse four-subsets are covered"
    return worst


def det_cols(q1, q2, q3):
    A = [[q1[r], q2[r], q3[r]] for r in range(3)]
    return det(A, [0, 1, 2])


def D_T(qs):
    d = det_cols(*qs); num_ = real(mul(d, cj(d)))
    den = Fr(1)
    for q in qs: den *= real(inner(q, q))
    return num_ / den


def check_hesse_minD():
    H = hesse_rays(); worst = Fr(0)
    for F in combinations(range(9), 4):
        m = min(D_T([H[i] for i in T]) for T in combinations(F, 3))
        assert m <= Fr(3, 8), f"Hesse quartet {F} has min D_T > 3/8"
        worst = max(worst, m)
    return worst


def check_admissible_hesse7():
    H = hesse_rays()
    for drop in combinations(range(9), 2):
        R = [H[i] for i in range(9) if i not in drop]
        S = frame(R, [Fr(1)] * 7)
        assert psd(msub(S, eye(Fr(3, 2)))) and psd(msub(eye(Fr(3)), S)), drop
    return 36


def check_fail4(C):
    rays = [vec(q) for q in C["rays"]]; n = len(rays); assert n == 4
    # conditioning
    w = [Fr(x) for x in C["w"]]; lo, hi = Fr(C["lo"]), Fr(C["hi"])
    assert all(x >= 0 for x in w) and lo > 0
    S = frame(rays, w)
    assert pos_def(msub(S, eye(lo))) and pos_def(msub(eye(hi), S)), "conditioning witness fails"
    kappa_bound = hi / lo
    assert kappa_bound <= Fr(C["kappa_claim"]), "kappa claim not implied"
    md = Fr(C["minD_claim"]); assert md >= Fr(3, 8), "minD claim below 3/8"
    for T in combinations(range(4), 3):
        assert D_T([rays[i] for i in T]) >= md, "a triple determinant of F' is below the minD claim"
    # costs supported on the orthogonal planes
    Y, s = [], []
    for q, gens in zip(rays, C["G"]):
        K = msub(eye(real(inner(q, q))), outer(q))
        Zm = zero()
        for g in gens: Zm = madd(Zm, outer(vec(g)))
        Yi = mmul(mmul(K, Zm), K)
        Kq = [_rowdot(K[i], q) for i in range(3)]
        assert all(e == Z0 for e in Kq)
        Y.append(Yi); s.append(tr(Yi))
    assert sum(s) > 0
    tau = Fr(1, 12)
    seen = set(); worst = None
    for rec in C["multisets"]:
        m = tuple(rec["labels"]); assert list(m) == sorted(m) and m not in seen; seen.add(m)
        Hm = [[num(e) for e in row] for row in rec["H"]]; assert hermitian(Hm)
        eta = [Fr(e) for e in rec["eta"]]
        for a in range(3):
            assert pos_def(msub(msub(Y[m[a]], Hm), eye(eta[a]))), f"PD fails at multiset {m} slot {a}"
        gap = tr(Hm) + sum(eta) - tau * sum(s[l] for l in m)
        assert gap > 0, f"no strict separation at {m}"
        worst = gap / sum(s) if worst is None else min(worst, gap / sum(s))
    assert seen == set(combinations_with_replacement(range(n), 3)), "not all 20 label multisets covered"
    return kappa_bound, worst


def run(C, quiet=False):
    hb = check_hesse(C["hesse"])
    hd = check_hesse_minD()
    na = check_admissible_hesse7()
    kb, gap = check_fail4(C["fail4"])
    assert Fr(C["fail4"]["kappa_claim"]) < Fr(C["hesse"]["claim"]), "F' is not better conditioned than every Hesse quartet"
    if not quiet:
        print(f"EXACT (H) all 126 Hesse four-subsets: kappa*(F) >= {C['hesse']['claim']}  (min certified {float(hb):.9f}; 2+sqrt3 = 3.732050808)")
        print(f"EXACT (A) all {na} Hesse seven-subsets admissible: (3/2)I <= S <= 3I with equal weights, kappa* <= 2")
        print(f"EXACT (F) four-ray F0: kappa*(F0) <= {C['fail4']['kappa_claim']} (witness {float(kb):.6f}); "
              f"four-label lock FAILS at v=3/4 for all 20 label multisets (min normalised gap {float(gap):.3e})")
        print(f"EXACT (DH) every Hesse quartet has min D_T <= 3/8 (max over quartets = {hd})")
        print(f"EXACT (DF) F0 has every triple D_T >= {C['fail4']['minD_claim']} >= 3/8")
        print(f"EXACT consequence: every quartet of Hesse and of each admissible Hesse seven-subset is dominated by F0 "
              f"(minD <= 3/8 <= minD(F0), kappa* >= {C['hesse']['claim']} > {C['fail4']['kappa_claim']} >= kappa*(F0)); "
              f"no monotone (kappa*, min D_T) four-ray rule extracts from Hesse.")
    return True


def mutations(C):
    muts = []
    def m1(c): c["hesse"]["claim"] = "38/10"
    def m2(c): c["hesse"]["subsets"].pop(17)
    def m3(c): c["hesse"]["subsets"][5]["y"] = c["hesse"]["subsets"][5]["x"]
    def m4(c): c["fail4"]["hi"] = str(Fr(c["fail4"]["hi"]) * Fr(9, 10))
    def m5(c): c["fail4"]["multisets"].pop(3)
    def m6(c):
        r = c["fail4"]["multisets"][0]; r["eta"][0] = str(Fr(r["eta"][0]) + 1)
    def m7(c):
        r = c["fail4"]["multisets"][7]; r["H"][0][0] = str(Fr(num(r["H"][0][0])[0]) + Fr(c["fail4"]["bump"]))
    def m8(c): c["fail4"]["kappa_claim"] = str(Fr(c["fail4"]["kappa_claim"]) - Fr(1, 10))
    def m9(c): c["fail4"]["minD_claim"] = "1/2"
    def m10(c): c["fail4"]["kappa_claim"] = "4"
    for name, f in [("hesse claim raised to 3.8", m1), ("one Hesse subset removed", m2),
                    ("Hesse dual Y replaced by X", m3), ("conditioning upper bound lowered 10%", m4),
                    ("one label multiset removed", m5), ("eta raised by 1", m6),
                    ("H[0][0] raised by bump", m7), ("kappa claim lowered by 1/10", m8),
                    ("F' minD claim raised to 1/2", m9), ("F' kappa claim raised above Hesse", m10)]:
        c = copy.deepcopy(C); f(c)
        try:
            run(c, quiet=True); muts.append((name, False))
        except AssertionError:
            muts.append((name, True))
    for name, rej in muts:
        print(("REJECTED" if rej else "ACCEPTED (BAD)"), "mutation:", name)
    assert all(r for _, r in muts), "a mutation was accepted"
    print(f"all {len(muts)} injected mutations rejected")


if __name__ == "__main__":
    C = json.load(open(CERT))
    run(C)
    mutations(C)
