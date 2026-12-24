# Z/3-graded extensions R = R_0 + R_1 + R_2 of R_0 = K(Rep Heis_p) (p=3), with R_1 = {y_0,y_1,y_2} of dim 3,
# K = Z3^2 acting on R_1 through pi(a,b) = a, X_1, X_2 acting by the all-ones matrix, y_i y_j = sum_k f(i+j+k) y_k^*.
# Checks all axioms, nilpotency (adjoint series) and the dual (Krein) numbers numerically.
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r2_lib import check_ring, adjoint_series, krein
from r2_ext import heis

def build(f, p=3):
    N0, dual0, d0 = heis(p)
    a = p * p; m0 = len(N0); n = m0 + 2 * p
    Y = lambda i: m0 + i % p; Ys = lambda i: m0 + p + i % p
    N = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(m0):
        for j in range(m0):
            for k in range(m0): N[i][j][k] = N0[i][j][k]
    pi = lambda g: g // p          # K element index 3a+b -> a
    for g in range(a):
        for i in range(p):
            for (u, v) in [(g, Y(i)), (Y(i), g)]: N[u][v][Y(i + pi(g))] = 1
            for (u, v) in [(g, Ys(i)), (Ys(i), g)]: N[u][v][Ys(i - pi(g))] = 1
    for X in range(a, m0):
        for i in range(p):
            for j in range(p):
                N[X][Y(i)][Y(j)] = N[Y(i)][X][Y(j)] = 1
                N[X][Ys(i)][Ys(j)] = N[Ys(i)][X][Ys(j)] = 1
    for i in range(p):
        for j in range(p):
            # y_i y_j^* = sum_{pi(g)=i-j} g + X_1 + ... + X_{p-1}
            for g in range(a):
                if pi(g) == (i - j) % p: N[Y(i)][Ys(j)][g] = N[Ys(j)][Y(i)][g] = 1
            for X in range(a, m0): N[Y(i)][Ys(j)][X] = N[Ys(j)][Y(i)][X] = 1
            for k in range(p):
                N[Y(i)][Y(j)][Ys(k)] = f[(i + j + k) % p]
                N[Ys(i)][Ys(j)][Y(k)] = f[(i + j + k) % p]
    dual = list(dual0) + [Ys(i) for i in range(p)] + [Y(i) for i in range(p)]
    return N, dual

if __name__ == '__main__':
    p = 3
    for f in itertools.product(range(4), repeat=3):
        if sum(f) != 3: continue
        N, dual = build(f, p)
        r = check_ring(N, dual)
        if r != 'ok': print(f, r); continue
        ser, nil = adjoint_series(N, dual)
        P, ch, d = krein(N)
        print(f, 'ring ok; nilpotent', nil, [len(s) for s in ser], 'min dual real %.6f, max |imag| %.1e' % (P.real.min(), abs(P.imag).max()))
