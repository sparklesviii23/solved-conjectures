"""Exact checks (rational arithmetic, standard library only) for PROOF.md.
A = R + gamma I and G = Q^H Q are diagonal in checks 1-4, so W = diag(w) is optimal without loss of generality
and k(alpha) is a linear program.  s always means sqrt(alpha)."""
from fractions import Fraction as F
from itertools import combinations

def k(s, a, g, eta2):
    """Exact LP value: min a.w, g.w = s^2, sum w <= (s-1)^2/eta^2, w >= 0 (enumerate all vertices)."""
    al, cap, best = s*s, (s-1)**2/eta2, None
    cand = [a[i]*al/g[i] for i in range(len(a)) if al/g[i] <= cap]
    for i, j in combinations(range(len(a)), 2):
        if g[i] == g[j]: continue
        wi = (al-g[j]*cap)/(g[i]-g[j]); wj = cap-wi
        if wi >= 0 and wj >= 0: cand.append(a[i]*wi+a[j]*wj)
    return min(cand) if cand else None

def edge(ai, gi, aj, gj):
    """Multiplier pair (mu, nu) with a + mu = nu g on both modes."""
    return (ai*gj-aj*gi)/(gi-gj), (ai-aj)/(gi-gj)

def check1():
    a, g, e2 = (F(1, 2), F(5)), (F(1), F(4)), F(1, 4)
    for i in range(0, 41):
        s = F(4, 3)+F(2, 3)*F(i, 40)
        assert k(s, a, g, e2) == -F(5, 2)*s*s+8*s-4
    assert (k(F(4, 3), a, g, e2), k(F(8, 5), a, g, e2), k(F(2), a, g, e2)) == (F(20, 9), F(12, 5), F(2))
    print("1 PASS  two antennas: k(16/9)=20/9, k(64/25)=12/5, k(4)=2; closed form exact at 41 points")

def check2():
    # A = [[1/2,d],[d,5]] with d = 1/100 does not commute with G = diag(1,4); eta = 1/2.
    d, mu, nu = F(1, 100), F(1), F(149, 100)
    p, q = F(1, 2)+mu-nu, 5+mu-4*nu
    assert p > 0 and p*q-d*d >= 0                                   # A + mu I - nu G is positive semidefinite
    lower = nu*F(64, 25)-mu*4*F(3, 5)**2                            # weak duality at alpha = 64/25
    s = F(27, 20); cap = 4*(s-1)**2; w2 = (s*s-cap)/3; w1 = cap-w2  # feasible diagonal W at alpha = s^2
    assert w1 >= 0 and w2 >= 0 and w1+4*w2 == s*s
    left, right = w1/2+5*w2, F(2)                                   # W = diag(4,0) at alpha = 4
    assert F(4, 3) < s and lower > left and lower > right
    print(f"2 PASS  full matrix, non-commuting: k(64/25) >= {float(lower):.4f} > max(k({float(s*s):.4f}) <= {float(left):.4f}, k(4) <= 2)")

def step(s, c):
    """One POTDC step from alpha = s^2 when the step stops at the mode with 1/g = c (eta = 1). Returns the new alpha."""
    return (s-1)/(1-1/s-c)

def check3():
    # eta = 1, g = (4, 25), a = (1, t): the start interval sqrt(alpha) in [5/4, 4/3] is trapped for every t > 25/4.
    for t in (F(20), F(100), F(10**4), F(10**8)):
        mu, nu = edge(F(1), F(4), t, F(25))
        assert mu > nu > 0 and mu/(mu-nu) > F(4, 3)                 # k increases on (5/4, 4/3]
        assert k(F(5, 4), (F(1), t), (F(4), F(25)), F(1)) == t/16 and k(F(2), (F(1), t), (F(4), F(25)), F(1)) == 1
    print("3 PASS  two-antenna family: false minimum t/16, optimum 1, t up to 10^8")

def family(V):
    S = 4*V
    g = (F(4), (S/(S-1))**2, (2*S/(2*S-1))**2); a = (F(1), V/(S-1)**2, 2/(2*S-1)**2)
    return S, a, g

def check4(cases):
    for S, V, a, g in cases:
        m1, n1 = edge(a[0], g[0], a[1], g[1]); m2, n2 = edge(a[1], g[1], a[2], g[2])
        assert m1 > m2 > 0 and a[0]/g[0] > a[1]/g[1] > a[2]/g[2]    # the three modes form a convex chain
        assert m1 > n1 and S*(m1-n1) > m1                          # k decreases just left of alpha = S^2
        assert n2*S > m2*(S-1)                                     # k increases just right of it
        lam = max(x/y for x, y in zip(g, a)); assert lam == 2*S*S
        th1, th2 = F(4), lam*1                                     # w0 = scaled principal eigenvector: cost 1
        mid = (th1+th2)/2; assert mid == S*S+2 > S*S
        assert m2 <= n2 or mid < (m2/(m2-n2))**2                   # the default start is left of the local maximum
        vals = [k(x, a, g, F(1)) for x in (F(2), S, 2*S)]; assert vals == [1, V, 2]
        # floating-point illustration only; convergence to S^2 follows from the exact assertions above and Lemma 3
        c = 1/g[1]; s = float(mid)**.5
        for _ in range(4000): s = float(step(s, float(c)))**.5
        assert abs(s/float(S)-1) < 1e-2
    return True

def check4a():
    for S in (F(25), F(40), F(100), F(10**4), F(10**7)):
        a, g = (F(1), F(25, 16)/(S-1)**2), (F(4), (S/(S-1))**2)
        mu, nu = edge(a[0], g[0], a[1], g[1]); th2 = max(x/y for x, y in zip(g, a)); start = (4+th2)/2
        assert th2 == 16*S*S/25 < S*S and mu > nu and start > (mu/(mu-nu))**2     # start is right of the local maximum
        assert k(F(2), a, g, F(1)) == 1 and k(4*S/5, a, g, F(1)) > 8*S/75 and k(S, a, g, F(1)) == F(25, 16)
    print("4a PASS two antennas: default start goes to theta_2, value > 8S/75, optimum 1; S up to 10^7")

def root_bounds(x, d=10**12):
    """Rational lower and upper bounds of sqrt(x)."""
    from math import isqrt
    n = isqrt(x.numerator*d*d//x.denominator); return F(n, d), F(n+1, d)

def check5():
    # A = diag(1/2,5), Q0 = diag(1,2), ||Q-Q0||_F <= 1/2.  maximin SINR = 1/min k = 1/2 (check 1; all pieces are concave or linear).
    # If the minimax SINR were <= 3/5, then |Q11|^2 <= 3/10 and |Q22|^2 <= 3, which needs a larger error than allowed.
    r1, r2 = F(5478, 10000), F(17321, 10000)
    assert r1*r1 > F(3, 10) and r2*r2 > 3
    assert (1-r1)**2+(2-r2)**2 > F(1, 4)
    err = lambda t, i: (1-root_bounds(t/2)[i])**2+(2-root_bounds(5*t)[i])**2       # i = 1: lower bound, i = 0: upper bound
    assert err(F(62348, 10**5), 1) > F(1, 4) > err(F(62349, 10**5), 0)
    print("5 PASS  minimax SINR is between 0.62348 and 0.62349; maximin SINR = 1/2 (two-antenna example of Theorem 1)")

if __name__ == "__main__":
    check1(); check2(); check3()
    cases = [(F(12), F(4), (F(1), F(4, 121), F(2, 529)), (F(4), F(144, 121), F(576, 529)))]
    for V in (2, 3, 5, 10, 100, 10**4, 10**6): S, a, g = family(F(V)); cases.append((S, F(V), a, g))
    check4(cases); print("4 PASS  three-antenna family: default start ends at V, optimum 1; V = 4 (S=12) and V up to 10^6 (S=4V)")
    check4a(); check5(); print("ALL PASS")
