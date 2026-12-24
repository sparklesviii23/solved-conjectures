# r3_topT_check.py -- exact sanity checks of the identities and inequalities used in Theorem T
# (proof_r3.md Section 3) on small n, with exact integers.  Not part of the proof; a guard against
# algebra slips.  Replay: python -I r3_topT_check.py
from fractions import Fraction as Fr
from math import comb
S = 262
# e[s][i] = e_i p(s)
e = [[0]*(S+2) for _ in range(S+1)]; e[0][0] = 1
for k in range(1, S+1):
    for n in range(k, S+1):
        a = e[n-k]; r = e[n]
        for j in range(n-k+1):
            if a[j]:
                r[j] += a[j]; r[j+1] += k*a[j]
def f(m, j):  # band formula, needs m - j <= m/2
    assert 2*(m-j) <= m
    return sum(e[s][i]*comb(m-s-i, j-i) for s in range(m-j+1) for i in range(min(s, j)+1))
bad = 0
for m in range(1, S+1):
    for j in range((m+1)//2, m+1):
        if 2*(m-j) <= m and f(m, j) != e[m][j]:
            bad += 1
print("band formula vs direct table, m <=", S, ": mismatches =", bad)

def chain(n, j):
    d = n - j; assert 2*d <= n-1
    fn, fm, fp = f(n, j), f(n-1, j), f(n+1, j)
    Q = Fr(fm*fp, fn*fn)
    W = {}
    for s in range(d+1):
        for i in range(s+1):
            if e[s][i]:
                W[(s, i)] = Fr(e[s][i]*comb(n-s-i, j-i), fn)
    Gp = Fr(n+1, d+1)
    Egp = sum(w*Fr(n+1-s-i, d+1-s) for (s, i), w in W.items())
    Egm = sum(w*Fr(d-s, n-s-i) for (s, i), w in W.items())
    nu = Fr(sum(e[d+1][i] for i in range(d+2)), fn)
    assert Q == Egm*(Egp + nu)
    X = {k: Fr(n+1-k[0]-k[1], d+1-k[0])/Gp for k in W}
    assert min(X.values()) >= 1
    EX = sum(W[k]*X[k] for k in W); VX = sum(W[k]*(X[k]-EX)**2 for k in W)
    Ei = sum(W[k]*k[1] for k in W)
    lhs = Egp*Egm
    bound = 1 + VX - Fr(j, 1)*0 - (j - Ei)/(n*(d+1))
    assert lhs <= bound, (n, j)
    # u^2 bound
    t1 = sum(W[k]*k[0]**2 for k in W if 2*k[0] <= d)*4*Fr(j*j, n*(d+1))
    t2 = sum(W[k]*k[0]**2 for k in W if 2*k[0] > d)*n*(d+1)
    assert n*(d+1)*VX <= t1 + t2
    # Z lower bound ingredient: R(s,i) >= delta^s (1-delta)^i (1 - s(s-1)/2d - i(i-1)/2j)
    for (s, i) in W:
        R = Fr(comb(n-s-i, d-s), comb(n, d))
        lo = Fr(d, n)**s*Fr(j, n)**i*(1 - Fr(s*(s-1), 2*d) - Fr(i*(i-1), 2*j))
        hi = Fr(d, n)**s*Fr(j, n-s)**i
        assert lo <= R <= hi
    return float(Q), float(lhs), float(bound), float(n*(d+1)*VX), float(Ei)
for (n, j) in [(41, 21), (101, 51), (101, 70), (201, 101), (201, 150), (301, 151), (401, 201), (401, 300), (523, 262), (523, 400)]:
    print("n=%d j=%d  Q=%.10f  E[g+]E[g-]=%.10f  <= bound %.10f   n(d+1)Var X=%.4f  E i=%.4f" % ((n, j) + chain(n, j)))
print("all chain checks passed")
