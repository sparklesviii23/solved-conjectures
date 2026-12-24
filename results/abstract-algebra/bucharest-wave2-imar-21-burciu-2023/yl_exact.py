"""Exact dual constants (eq. (2.10) of 2302.07604, h_l = 1) for the Fibonacci fusion ring
K = Z[tau]/(tau^2 - 1 - tau), the Grothendieck ring of both the Fibonacci and the Yang-Lee
categories.  Normalisation mu_1 = FPdim (the source's choice) versus mu_1 = categorical
dimension of the Yang-Lee category (dim tau = (1 - sqrt5)/2)."""
import sympy as sp

r5 = sp.sqrt(5)
phi = (1 + r5) / 2
chars = {"mu_FP": [sp.Integer(1), phi], "mu_YL": [sp.Integer(1), 1 - phi]}     # values on (1, tau)


def dual(mu1):
    # p_k(i,j) = (1/n_k) sum_l mu_i(x_l) mu_j(x_l) conj(mu_k(x_l)) / mu1(x_l)
    names = list(chars)
    n = {k: sp.expand(sum(sp.expand(sp.S(v) ** 2) for v in chars[k])) for k in names}
    out = {}
    for i in names:
        for j in names:
            for k in names:
                s = sum(chars[i][l] * chars[j][l] * chars[k][l] / mu1[l] for l in range(2))
                out[(i, j, k)] = sp.radsimp(sp.simplify(s / n[k]))
    return out


for label, mu1 in [('mu_1 = FPdim', chars['mu_FP']), ('mu_1 = Yang-Lee categorical dim', chars['mu_YL'])]:
    print(label)
    for key, v in dual(mu1).items():
        print('  p_%s(%s,%s) = %s  (%.6f)' % (key[2], key[0], key[1], v, float(v)))
