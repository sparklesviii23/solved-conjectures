"""Borel-Weil-Bott search over irreducible homogeneous bundles on P^n.
E = S_lambda(Q) (x) O(t), Q = T(-1) (rank n), lambda dominant for GL_n with lambda_n = 0.
Checks: (1) the vanishing window of Theorem A(1) for every globally generated E;
(2) Conjecture 0.3 membership for g.g. E with H^0(E*) = H^1(E*) = 0 and c1 <= n-1.
Usage: python3 bwb_search.py [nmax] [lmax] [tmax]"""
import sys, itertools
from fractions import Fraction

def dimGL(mu):  # Weyl dimension formula for GL_m, mu non-increasing
    m = len(mu); num = Fraction(1)
    for i in range(m):
        for j in range(i + 1, m):
            num *= Fraction(mu[i] - mu[j] + j - i, j - i)
    return int(num)

def bwb(lam, t, n):
    """Return (degree q, dim) of the unique nonzero cohomology of S_lam Q (x) O(t), or None."""
    w = list(lam) + [-t]
    rho = list(range(n + 1, 0, -1))
    v = [a + b for a, b in zip(w, rho)]
    if len(set(v)) < len(v):
        return None
    inv = sum(1 for i in range(len(v)) for j in range(i + 1, len(v)) if v[i] < v[j])
    s = sorted(v, reverse=True)
    mu = [a - b for a, b in zip(s, rho)]
    return inv, dimGL(mu)

def h(q, lam, t, n):
    r = bwb(lam, t, n)
    return r[1] if r and r[0] == q else 0

def dual(lam, t):  # (S_lam Q (x) O(t))^* = S_{-lam reversed} Q (x) O(-t); renormalise last entry 0
    d = [-x for x in reversed(lam)]
    k = d[-1]
    return tuple(x - k for x in d), -t + k  # det Q = O(1)

def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    lmax = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    tmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    window_viol = 0; tested = 0; found = []
    for n in range(3, nmax + 1):
        for lam in itertools.product(range(lmax, -1, -1), repeat=n - 1):
            if any(lam[i] < lam[i + 1] for i in range(len(lam) - 1)):
                continue
            lam = tuple(lam) + (0,)
            rk = dimGL(lam)
            for t in range(0, tmax + 1):
                if h(0, lam, t, n) == 0:
                    continue  # not g.g. (irreducible homogeneous: g.g. iff H^0 != 0)
                c1 = Fraction(sum(lam) * rk, n) + t * rk
                assert c1.denominator == 1
                c1 = int(c1); tested += 1
                # (1) vanishing window: H^i(E(s)) = 0 for 1<=i<=n-2 unless -c1 <= s <= c1-n-1
                for s in range(-t - lam[0] - n - 3, -t + n + 3):  # outside: last weight entry extreme, degree 0 or n
                    r = bwb(lam, t + s, n)
                    if r and 1 <= r[0] <= n - 2 and not (-c1 <= s <= c1 - n - 1):
                        window_viol += 1
                # (2) conjecture membership
                if 1 <= c1 <= n - 1:
                    dl, dt = dual(lam, t)
                    if h(0, dl, dt, n) == 0 and h(1, dl, dt, n) == 0:
                        name = None
                        if all(x == 0 for x in lam): name = "O(%d)" % t
                        elif lam == (1,) + (0,) * (n - 1) and t == 0: name = "T(-1)=P(O(1))"
                        elif lam == (1, 1) + (0,) * (n - 2) and t == 0: name = "Lambda^2 T(-1)=Omega^{n-2}(n-1)"
                        elif lam == (1,) * (n - 1) + (0,) and t == 0: name = "Lambda^{n-1}T(-1)=Omega(2)"
                        found.append((n, lam, t, c1, rk, name))
    print("g.g. irreducible bundles tested:", tested)
    print("vanishing-window violations:", window_viol)
    bad = [f for f in found if f[5] is None]
    print("normalized g.g. with 1<=c1<=n-1:", len(found), " not in (i)-(iii):", len(bad))
    for f in found:
        print("  n=%d lam=%s t=%d c1=%d rk=%d -> %s" % f)

if __name__ == "__main__":
    main()
