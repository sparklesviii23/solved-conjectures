"""Round 2, part 1: exact checks of the local identities used in the all-n proofs (answer_r2.md
sections 2-3), and of Prop. A (fixed-point formula for Z._k from the derived fibre product).
These are sanity checks on finitely many partitions; the proofs in answer_r2.md are for all n.
Run: python -I r2_lemmas.py
"""
import sys, time, random
import sympy as sp
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from r2_core import *

t0 = time.time()
T1, T2 = sp.Rational(3, 7), sp.Rational(-5, 2)
Q = T1 * T2
D = (1 - T1) * (1 - T2)
NMAX = 6


def ok(b):
    return "True" if b else "FALSE"


# (a) closed form of A
good = True
for n in range(NMAX + 1):
    for lam in partitions(n):
        for a in addable(lam):
            V = cadd(cmul({wt(a): 1}, cdual(Uch(lam))), csc(ONE, -1))
            good &= sp.simplify(Aclosed(lam, a, T1, T2) - 1 / Lam(V, T1, T2)) == 0
print("(a) A(lam,a) closed form = 1/Lam(a conj(U)-1), n<=%d:" % NMAX, ok(good))

# (b) A(lam+a,b) = A(lam,b) g(b/a) for b addable to lam and to lam+a, b not adjacent to a
good, cnt = True, 0
for n in range(NMAX):
    for lam in partitions(n):
        for a in addable(lam):
            la = add_cell(lam, a)
            for b in addable(la):
                if b in addable(lam):
                    x = mono(wt(b), T1, T2) / mono(wt(a), T1, T2)
                    good &= (Aclosed(la, b, T1, T2) - Aclosed(lam, b, T1, T2) * g_fun(x, T1, T2)) == 0
                    cnt += 1
print("(b) A(lam+a,b) = A(lam,b) g(b/a), %d cases:" % cnt, ok(good))

# (c) B closed form vs -r^{-1} Lam(T_mu)/Lam(T_lam) A(lam, r)
good = True
for n in range(1, NMAX + 1):
    for mu in partitions(n):
        for r in removable(mu):
            lam = rem_cell(mu, r)
            ref = -Lam(Tch(mu), T1, T2) / Lam(Tch(lam), T1, T2) * Aclosed(lam, r, T1, T2) / mono(wt(r), T1, T2)
            good &= (Bclosed(mu, r, T1, T2) - ref) == 0
print("(c) B(mu,r) closed form, n<=%d:" % NMAX, ok(good))

# (d) B(mu+a, r) = B(mu, r) zeta(r/a), r removable from mu and from mu+a
good, cnt = True, 0
for n in range(1, NMAX):
    for mu in partitions(n):
        for a in addable(mu):
            ma = add_cell(mu, a)
            for r in removable(mu):
                if r in removable(ma):
                    x = mono(wt(r), T1, T2) / mono(wt(a), T1, T2)
                    good &= (Bclosed(ma, r, T1, T2) - Bclosed(mu, r, T1, T2) * zeta(x, T1, T2)) == 0
                    cnt += 1
print("(d) B(mu+a,r) = B(mu,r) zeta(r/a), %d cases:" % cnt, ok(good))

# (e) Phi_lam(z) = -q z h_lam(z) and the residue values at addable/removable cells
z0 = sp.Rational(11, 13)
good = True
for n in range(NMAX + 1):
    for lam in partitions(n):
        def Phi(z):
            r = sp.Integer(1)
            for s in removable(lam):
                x = mono(wt(s), T1, T2)
                r *= (1 - Q * x / z) / (1 - z / x)
            for a in addable(lam):
                x = mono(wt(a), T1, T2)
                r *= (1 - Q * z / x) / (1 - x / z)
            return r
        good &= (Phi(z0) + Q * z0 * hfun(lam, z0, T1, T2)) == 0
        zs = sp.Symbol('zs')
        for a in addable(lam):
            x = mono(wt(a), T1, T2)
            lim = sp.limit((1 - x / zs) * Phi(zs), zs, x)
            AB = Aclosed(lam, a, T1, T2) * Bclosed(add_cell(lam, a), a, T1, T2)
            good &= sp.simplify(AB + D / (1 - Q) * lim / x) == 0
        for s in removable(lam):
            x = mono(wt(s), T1, T2)
            lim = sp.limit((1 - x / zs) * Phi(zs), zs, x)
            BA = Bclosed(lam, s, T1, T2) * Aclosed(rem_cell(lam, s), s, T1, T2)
            good &= sp.simplify(BA - D / (1 - Q) * lim / x) == 0
        if n > 4:
            break
print("(e) Phi_lam = -q z h_lam and residue values AB, BA (n<=5 sample):", ok(good))

# (f) Prop. A: e_{d.} from T^vir of Z._k (k = 2, 3, 4) equals the path formula
#     chi^d * prod A * prod_j 1/(1 - q y_j / y_{j+1})   (y_1 first added)
def cflag(d):
    k = len(d)
    def c(*y):  # y in addition order; z_i = y_{k+1-i}
        zz = list(reversed(y))
        v = sp.Integer(1)
        for i in range(k):
            v *= zz[i] ** d[i]
        for i in range(k - 1):
            v /= (1 - Q * zz[i + 1] / zz[i])
        return v
    return c

for d, nm in [((0, 1), 4), ((2, -1), 4), ((0, 0, 1), 3), ((1, -1, 2), 3), ((0, 0, 0, 1), 2)]:
    M1 = flag_matrix_tvir(d, nm, T1, T2) if False else None
    good = True
    for n in range(nm + 1):
        A1 = flag_matrix_tvir(d, n, T1, T2)
        A2 = pathsum_matrix(cflag(d), len(d), n, T1, T2)
        good &= all(sp.simplify(A1.get(kk, 0) - A2.get(kk, 0)) == 0 for kk in set(A1) | set(A2))
    print("(f) Z._%d T^vir formula = path formula, d=%s, n<=%d:" % (len(d), d, nm), ok(good))

# (g) zero weights: T^vir Z._k has no trivial weight and is a signed sum of honest
#     reps without trivial weight; count fixed flags checked.
cnt, good = 0, True
for k in (3, 4):
    for n in range(4 if k == 3 else 3):
        for lam in partitions(n):
            for seq, fin in paths(lam, k):
                T = TZk(lam, seq)
                good &= (0, 0) not in T
                good &= sum(T.values()) == 2 * n + k + 1
                states = [lam]
                for c in seq:
                    states.append(add_cell(states[-1], c))
                for j in range(k - 1):
                    T2c = TZ2(states[j], seq[j], seq[j + 1])
                    good &= (0, 0) not in T2c and all(v > 0 for v in T2c.values())
                cnt += 1
print("(g) no trivial weight in T^vir Z._k (k=3,4), dim = 2n+k+1, %d fixed flags:" % cnt, ok(good))
print("elapsed %.1fs" % (time.time() - t0))
