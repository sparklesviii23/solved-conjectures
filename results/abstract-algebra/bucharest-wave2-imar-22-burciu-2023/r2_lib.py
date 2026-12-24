# Shared tools: commutative fusion ring checks, adjoint series (nilpotency), characters, dual (Krein) numbers.
# Dual structure constants (source eq. 2.10 with h_l = 1, mu_1 = FPdim):
#   p_k(i,j) = (1/n_k) sum_l mu_i(x_l) mu_j(x_l) conj(mu_k(x_l)) / d_l,  n_k = sum_l |mu_k(x_l)|^2.
import numpy as np, itertools

def check_ring(N, dual):
    n = len(N)
    for i in range(n):
        for j in range(n):
            if N[0][i][j] != (1 if i == j else 0) or N[i][0][j] != (1 if i == j else 0): return 'unit'
            for k in range(n):
                if N[i][j][k] != N[j][i][k]: return 'comm'
                if N[i][j][k] < 0: return 'neg'
                # Frobenius: N_ij^k = N_{i* k}^j
                if N[i][j][k] != N[dual[i]][k][j]: return 'frob'
            if N[i][j][0] != (1 if j == dual[i] else 0): return 'dual'
    for i, j, k, l in itertools.product(range(n), repeat=4):
        if sum(N[i][j][s] * N[s][k][l] for s in range(n)) != sum(N[j][k][s] * N[i][s][l] for s in range(n)):
            return 'assoc'
    return 'ok'

def generated(N, S):
    n = len(N); S = set(S) | {0}
    while True:
        new = set(S)
        for a in S:
            for b in S:
                new |= {k for k in range(n) if N[a][b][k]}
        if new == S: return S
        S = new

def adjoint_series(N, dual):
    n = len(N); cur = set(range(n)); series = [sorted(cur)]
    while True:
        gens = {k for x in cur for k in range(n) if N[x][dual[x]][k]}
        nxt = generated(N, gens)
        series.append(sorted(nxt))
        if nxt == cur: return series, (len(nxt) == 1)
        cur = nxt

def characters(N):
    n = len(N)
    L = [np.array([[N[i][j][k] for j in range(n)] for k in range(n)], dtype=float) for i in range(n)]  # L_i[k][j]=N_ij^k
    rng = np.random.default_rng(1)
    M = sum(rng.normal() * L[i] for i in range(n))
    w, V = np.linalg.eig(M)
    chars = []
    for c in range(n):
        v = V[:, c]
        # eigenvector v of L_i acting on column vectors: L_i v = mu_i v ; use row-eigen: mu(x_i)
        mu = np.array([ (L[i] @ v)[np.argmax(abs(v))] / v[np.argmax(abs(v))] for i in range(n)])
        chars.append(mu)
    return chars

def krein(N):
    n = len(N); ch = characters(N)
    # FPdim = character with all values positive real and maximal
    fp = max(ch, key=lambda m: m.real.sum())
    d = fp.real
    nk = [sum(abs(m) ** 2) for m in ch]
    P = np.zeros((n, n, n), dtype=complex)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                P[i, j, k] = sum(ch[i][l] * ch[j][l] * np.conj(ch[k][l]) / d[l] for l in range(n)) / nk[k]
    return P, ch, d
