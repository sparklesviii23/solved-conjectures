# r4_topT_check.py -- exact (rational) sanity checks of the identities and inequalities behind Theorem T'
# (proof_r4.md, Section 2) on small n, including delta = d/n > 1/2 where the length constraint matters.
# Not part of the proof; a guard against algebra slips.  Replay: python -I r4_topT_check.py
from fractions import Fraction as Fr
from math import comb
S = 160
# partitions of s by multiplicities -> table w[s][L][i] = sum over mu |- s with l(mu) <= L of e_i(mu)
# computed as g[s][l][i] = sum over mu |- s with l(mu) = l exactly of e_i(mu)
g = [[[0]*(S+2) for _ in range(S+2)] for _ in range(S+1)]
g[0][0][0] = 1
for k in range(1, S+1):                     # add parts of size k (any multiplicity), in place
    for s in range(k, S+1):
        for l in range(1, s+1):
            a = g[s-k][l-1]; r = g[s][l]
            for i in range(0, s-k+1):
                if a[i]:
                    r[i] += a[i]; r[i+1] += k*a[i]
def W(s, L, i):
    return sum(g[s][l][i] for l in range(0, min(L, s)+1))
e = [[sum(g[s][l][i] for l in range(s+1)) for i in range(s+1)] for s in range(S+1)]   # e_ip(s)
# direct e_jp(m) from the same table: e_jp(m) = e[m][j]
def f_rep(m, j):            # Lemma T1': sum over s <= m-j, mu |- s, l(mu) <= m-s, of e_i(mu) C(m-s-i, j-i)
    return sum(W(s, m-s, i)*comb(m-s-i, j-i) for s in range(m-j+1) for i in range(min(s, j)+1))
bad = 0
for m in range(1, 81):
    for j in range(0, m+1):
        if f_rep(m, j) != e[m][j]:
            bad += 1
print("Lemma T1' (all j <= m <= 80): mismatches =", bad)
assert bad == 0

def chain(n, j):
    d = n - j
    fn, fm, fp = e[n][j], e[n-1][j], e[n+1][j]
    Q = Fr(fm*fp, fn*fn)
    I = [(s, i) for s in range(d+1) for i in range(min(s, j)+1)]
    w = {(s, i): W(s, n-1-s, i) for (s, i) in I}
    Bn = lambda m, s, i: comb(m-s-i, j-i) if s <= m-j else 0
    fw = sum(w[k]*Bn(n, *k) for k in I)
    pi = {k: Fr(w[k]*Bn(n, *k), fw) for k in I if w[k]*Bn(n, *k)}
    assert fm == sum(w[k]*Bn(n-1, *k) for k in I)
    extra = sum((W(s, n+1-s, i) - W(s, n-1-s, i))*Bn(n+1, s, i) for (s, i) in I)
    new = sum(W(d+1, j, i) for i in range(min(d+1, j)+1))
    assert fp == sum(w[k]*Bn(n+1, *k) for k in I) + extra + new
    assert fn >= fw
    gp = {k: Fr(n+1-k[0]-k[1], d+1-k[0]) for k in pi}
    gm = {k: Fr(d-k[0], n-k[0]-k[1]) for k in pi}
    Egp = sum(pi[k]*gp[k] for k in pi); Egm = sum(pi[k]*gm[k] for k in pi)
    nu = Fr(new, fw); nux = Fr(extra, fw)
    assert Q <= Egm*(Egp + nu + nux)
    G = Fr(n+1, d+1)
    X = {k: gp[k]/G for k in pi}
    EX = sum(pi[k]*X[k] for k in pi); EinvX = sum(pi[k]/X[k] for k in pi)
    Ei = sum(pi[k]*k[1] for k in pi)
    worst = None
    for b in [Fr(1), EX, Fr(1, 1) + Fr(1, 10*n)]:
        EV = sum(pi[k]*(X[k]-b)**2/X[k] for k in pi)
        bound = 1 + EinvX*EV - EX*(j - Ei)/(n*(d+1))
        assert Egp*Egm <= bound, (n, j, b)
        worst = bound
    # Extra bound: Extra <= (n+1) sum_{s >= n/2} sum_{mu |- s, l <= n+1-s} e_i(mu) B_n(s,i)
    xb = (n+1)*sum(W(s, n+1-s, i)*Bn(n, s, i) for (s, i) in I if 2*s >= n)
    assert extra <= xb
    # New bound with z-marking, z = 1/2, x = 1/2: New <= z^-j x^-(d+1) prod_k 1/(1 - z(1+k)x^k)
    z = Fr(1, 2); x = Fr(1, 3)
    P = Fr(1)
    for k in range(1, 60):
        P /= (1 - z*(1+k)*x**k)
    assert new <= P / z**j / x**(d+1)
    # R(s,i) = B_n(s,i)/C(n,d) = (d)_s (j)_i/(n)_{s+i}
    for (s, i) in I:
        R = Fr(Bn(n, s, i), comb(n, d))
        num = 1
        for t in range(s): num *= (d - t)
        for t in range(i): num *= (j - t)
        den = 1
        for t in range(s+i): den *= (n - t)
        assert R == Fr(num, den)
    return float(Q), float(Egp*Egm), float(worst), float(nu), float(nux)
for (n, j) in [(40, 12), (60, 15), (80, 20), (100, 25), (120, 30), (150, 35), (150, 60), (158, 40)]:
    print("n=%d j=%d (delta=%.2f) Q=%.10f E[g+]E[g-]=%.10f <= bound %.10f  nu=%.2e nu_x=%.2e"
          % ((n, j, (n-j)/n) + chain(n, j)))
print("all T' chain checks passed")
