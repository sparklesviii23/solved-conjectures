"""EXACT standalone verifier (python3 -IS, standard library only) for the Q-free rank-1 dual analysis.

Arithmetic is in Q(w), w = exp(2 pi i/3): a number is (a, b) = a + b w with Fractions a, b.

Checked claims
 (P) Pair lemma, algebraic core.  For x >= y >= 0:
        225 (x+y)^2 - 324 x y - (11x + 13y)^2 = 8 (13x - 7y)(x - y)   (polynomial identity, checked
     coefficient-wise), hence >= 0.  With m(i,i,j) = (x + y - R)/2, R^2 = (x+y)^2 - 4xy c, this gives
     m(i,i,j) <= (2x+y)/15 whenever c = |<v_i,v_j>|^2 <= 9/25: the pattern (i,i,j) wins at v = 4/5.
 (P') Same at v = 3/4: 36(x+y)^2 - 63xy - (4x+5y)^2 = (20x-11y)(x-y); pattern (i,i,j) wins when c <= 7/16.
 (C) Counterexample to the Target Theorem at v = 4/5.  Three rays v_k = (0, 2, z_k) with z_k in Q(w),
     |z_k| = 1 (checked exactly).  Exact weights w_k give (4/5) I - sum_k w_k P_k  PSD (principal minors),
     so Pinch 1 holds.  Exact rational s_k > 0 and, for each of the 10 label multisets m = (l1<=l2<=l3),
     a Hermitian H_m and reals eta_{m,a} with
        s_{l_a} P_{l_a} - H_m - eta_{m,a} I  > 0      (exact LDL pivots)
        tr H_m + sum_a eta_{m,a}  >  tau * sum_a s_{l_a},   tau = 1/15.
     Hence for EVERY orthonormal basis and EVERY labelling,
        sum_a s_{l_a} (1/15 - |<u_a, v_{l_a}>|^2)  <  0,
     so  max_U sum_a max_i s_i (1/15 - |<u_a,v_i>|^2) < 0:  the Target Theorem's claim (1) is FALSE.
     Also checked: every pair overlap exceeds 9/25 (so (P) cannot apply), and the Bloch height
     (|2|^2 - |z|^2)/(|2|^2 + |z|^2) = 3/5 of every ray.

Run:  (cd /tmp && python3 -IS /abs/path/verify_rank1_dual.py)      # checks + injected mutations
"""
import copy, json, os
from fractions import Fraction as Fr
from itertools import combinations, combinations_with_replacement

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, "rank1_certificates.json")

Z0 = (Fr(0), Fr(0))
def num(s):
    if isinstance(s, (list, tuple)): return (Fr(s[0]), Fr(s[1]))
    return (Fr(s), Fr(0))
def add(x, y): return (x[0] + y[0], x[1] + y[1])
def sub(x, y): return (x[0] - y[0], x[1] - y[1])
def mul(x, y):
    a, b = x; c, d = y; return (a * c - b * d, a * d + b * c - b * d)
def cj(x): return (x[0] - x[1], -x[1])
def sc(f, x): return (f * x[0], f * x[1])
def real(x):
    if x[1] != 0: raise AssertionError("expected a real element of Q(w)")
    return x[0]
def vec(v): return [num(e) for e in v]
def inner(u, v):
    s = Z0
    for a, b in zip(u, v): s = add(s, mul(cj(a), b))
    return s
def outer(u): return [[mul(a, cj(b)) for b in u] for a in u]
def madd(A, B): return [[add(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def msub(A, B): return [[sub(a, b) for a, b in zip(r, s)] for r, s in zip(A, B)]
def mscale(f, A): return [[sc(f, a) for a in r] for r in A]
def eye(f=Fr(1)): return [[(f, Fr(0)) if i == j else Z0 for j in range(3)] for i in range(3)]
def zero(): return [[Z0] * 3 for _ in range(3)]
def tr(A): return real(add(add(A[0][0], A[1][1]), A[2][2]))
def hermitian(A): return all(A[i][j] == cj(A[j][i]) for i in range(3) for j in range(3))
def proj(q): return mscale(1 / real(inner(q, q)), outer(q))


def pos_def(A):
    assert hermitian(A)
    M = [r[:] for r in A]
    for k in range(3):
        p = real(M[k][k])
        if p <= 0: return False
        for i in range(k + 1, 3):
            f = sc(1 / p, M[i][k])
            for j in range(k + 1, 3): M[i][j] = sub(M[i][j], mul(f, M[k][j]))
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
    assert hermitian(A)
    return all(real(det(A, list(c))) >= 0 for r in (1, 2, 3) for c in combinations(range(3), r))


# ------------------------------------------------------------------ (P) pair lemma
def poly_mul(p, q):
    out = {}
    for (a, b), c in p.items():
        for (d, e), f in q.items():
            out[(a + d, b + e)] = out.get((a + d, b + e), 0) + c * f
    return out
def poly_add(*ps):
    out = {}
    for p in ps:
        for k, c in p.items(): out[k] = out.get(k, 0) + c
    return {k: c for k, c in out.items() if c != 0}
def poly_scale(f, p): return {k: f * c for k, c in p.items()}


def check_pair_lemma(C):
    k = C["pair"]
    X, Y = {(1, 0): 1}, {(0, 1): 1}
    s = poly_add(X, Y)
    lhs = poly_add(poly_scale(k["a"], poly_mul(s, s)), poly_scale(-k["b"], poly_mul(X, Y)),
                   poly_scale(-1, poly_mul(poly_add(poly_scale(k["c"], X), poly_scale(k["d"], Y)),
                                           poly_add(poly_scale(k["c"], X), poly_scale(k["d"], Y)))))
    rhs = poly_scale(8, poly_mul(poly_add(poly_scale(13, X), poly_scale(-7, Y)), poly_add(X, poly_scale(-1, Y))))
    assert lhs == rhs, "pair-lemma identity fails"
    # the identity is the squared form of R >= (11x+13y)/15 under 4c <= 4*9/25 = 324/225 * ... check constants
    assert Fr(k["b"], k["a"]) == 4 * Fr(9, 25), "pair-lemma threshold is not 4*9/25"
    # (x+y) - 2(2x+y)/15 = (11x + 13y)/15 :
    assert Fr(15) - 4 == k["c"] and Fr(15) - 2 == k["d"], "pair-lemma linear form is not 11x+13y"
    # (P') tau = 1/12 version:  R >= (x+y) - 2(2x+y)/12 = (4x+5y)/6 ; with c <= 7/16 (4c <= 63/36):
    #      36(x+y)^2 - 63xy - (4x+5y)^2 = (20x - 11y)(x - y) >= 0 for x >= y.
    lhs2 = poly_add(poly_scale(36, poly_mul(s, s)), poly_scale(-63, poly_mul(X, Y)),
                    poly_scale(-1, poly_mul(poly_add(poly_scale(4, X), poly_scale(5, Y)),
                                            poly_add(poly_scale(4, X), poly_scale(5, Y)))))
    rhs2 = poly_mul(poly_add(poly_scale(20, X), poly_scale(-11, Y)), poly_add(X, poly_scale(-1, Y)))
    assert lhs2 == rhs2 and Fr(63, 36) == 4 * Fr(7, 16), "tau=1/12 pair-lemma identity fails"
    return True


# ------------------------------------------------------------------ (C) counterexample
def check_counterexample(C):
    E = C["counterexample"]
    tau = Fr(E["tau"]); assert tau == Fr(1, 15), "the claim concerns tau = 1/15 (v = 4/5)"
    rays = [vec(q) for q in E["rays"]]; n = len(rays)
    for q in rays:
        assert q[0] == Z0 and q[1] == (Fr(2), Fr(0)), "ray must be (0, 2, z)"
        assert real(mul(q[2], cj(q[2]))) == 1, "|z| != 1"
        nn = real(inner(q, q)); assert (Fr(4) - 1) / nn == Fr(3, 5)   # Bloch height (4-|z|^2)/(4+|z|^2)
    P = [proj(q) for q in rays]
    for i, j in combinations(range(n), 2):
        g = inner(rays[i], rays[j])
        c = real(mul(g, cj(g))) / (real(inner(rays[i], rays[i])) * real(inner(rays[j], rays[j])))
        assert c > Fr(9, 25), "a pair overlap is <= 9/25 (pair lemma would apply)"
    w = [Fr(x) for x in E["w"]]; assert all(x >= 0 for x in w) and sum(w) == 1
    V = zero()
    for x, Pi in zip(w, P): V = madd(V, mscale(x, Pi))
    assert psd(msub(eye(Fr(4, 5)), V)), "Pinch 1 fails"
    s = [Fr(x) for x in E["s"]]; assert all(x > 0 for x in s)
    Y = [mscale(si, Pi) for si, Pi in zip(s, P)]
    seen, worst = set(), None
    for rec in E["multisets"]:
        m = tuple(rec["labels"]); assert list(m) == sorted(m) and m not in seen; seen.add(m)
        H = [[num(e) for e in row] for row in rec["H"]]; assert hermitian(H)
        eta = [Fr(e) for e in rec["eta"]]
        for a in range(3):
            assert pos_def(msub(msub(Y[m[a]], H), eye(eta[a]))), f"PD fails at {m} slot {a}"
        gap = tr(H) + sum(eta) - tau * sum(s[l] for l in m)
        assert gap > 0, f"no strict loss at {m}"
        worst = gap if worst is None else min(worst, gap)
    assert seen == set(combinations_with_replacement(range(n), 3)), "label multisets not all covered"
    return worst / sum(s)


def run(C, quiet=False):
    check_pair_lemma(C)
    g = check_counterexample(C)
    if not quiet:
        print("EXACT (P) pair lemma: 225(x+y)^2 - 324xy - (11x+13y)^2 = 8(13x-7y)(x-y); pattern (i,i,j) wins at v=4/5 "
              "whenever |<v_i,v_j>|^2 <= 9/25 (any n, any other rays, any s)")
        print("EXACT (P') pair lemma at v=3/4: 36(x+y)^2 - 63xy - (4x+5y)^2 = (20x-11y)(x-y); pattern (i,i,j) wins "
              "whenever |<v_i,v_j>|^2 <= 7/16")
        print("EXACT (C) coplanar triple at Bloch height 3/5: lambda_max(V(w)) <= 4/5 (Pinch 1), all pair overlaps > 9/25,")
        print(f"          and for the stated s EVERY labelled basis has payoff <= -{float(g):.3e} * sum(s) at tau = 1/15.")
        print("EXACT consequence: claim (1) of the Target Theorem (v = 4/5 under Pinch 1 alone) is FALSE.")
    return True


def mutations(C):
    res = []
    def m1(c): c["counterexample"]["tau"] = "1/12"
    def m2(c): c["counterexample"]["multisets"].pop(4)
    def m3(c):
        r = c["counterexample"]["multisets"][0]; r["eta"][1] = str(Fr(r["eta"][1]) + 1)
    def m4(c): c["counterexample"]["w"] = ["1", "0", "0"]
    def m5(c):
        q = c["counterexample"]["rays"][1]; q[2] = [str(Fr(q[2][0]) * 2), str(Fr(q[2][1]) * 2)]
    def m6(c): c["pair"]["b"] = c["pair"]["b"] + 1
    def m7(c): c["counterexample"]["s"][0] = "0"
    def m8(c):
        r = c["counterexample"]["multisets"][2]; r["H"][1][1] = [str(Fr(r["H"][1][1][0]) + Fr(c["counterexample"]["bump"])), "0"]
    for name, f in [("tau raised to 1/12", m1), ("one multiset removed", m2), ("eta raised by 1", m3),
                    ("pinch witness replaced by a vertex", m4), ("a ray moved off the 3/5 cone", m5),
                    ("pair-lemma constant changed", m6), ("one cost weight set to 0", m7), ("H[1][1] raised by bump", m8)]:
        c = copy.deepcopy(C); f(c)
        try:
            run(c, quiet=True); res.append((name, False))
        except (AssertionError, ZeroDivisionError):
            res.append((name, True))
    for name, rej in res: print(("REJECTED" if rej else "ACCEPTED (BAD)"), "mutation:", name)
    assert all(r for _, r in res), "a mutation was accepted"
    print(f"all {len(res)} injected mutations rejected")


if __name__ == "__main__":
    C = json.load(open(CERT))
    run(C); mutations(C)
