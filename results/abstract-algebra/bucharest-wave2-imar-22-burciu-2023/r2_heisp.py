# Z/p-graded rings R = R_0 + R_1 + ... + R_{p-1}, R_0 = K(Rep Heis_p) (K = Z_p^2 invertibles, X_1..X_{p-1} of dim p),
# R_u = {y_{u,i} : i in Z_p}, dim p each, y_{u,i}^* = y_{-u,i}, a.y_{u,i} = y_{u, i + u*pi(a)} (pi = first coordinate),
# X_l.y_{u,i} = sum_k y_{u,k},  y_{u,i} y_{-u,j} = sum_{a: j + u pi(a) = i} a + sum_l X_l,
# N_{y_{u,i} y_{v,j}}^{y_{w,k}^*} = G_{{u,v,w}}(i/u + j/v + k/w)  for u+v+w = 0 (all nonzero), sum_L G(L) = p.
# usage: python r2_heisp.py p
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r2_ext import heis

def comps(total, parts):
    if parts == 1: yield (total,); return
    for a in range(total + 1):
        for rest in comps(total - a, parts - 1): yield (a,) + rest

def build(p, G):
    N0, dual0, d0 = heis(p); r0 = len(N0); a2 = p * p
    n = r0 + (p - 1) * p
    Y = lambda u, i: r0 + (u % p - 1) * p + (i % p)
    N = np.zeros((n, n, n), dtype=np.int64)
    N[:r0, :r0, :r0] = np.array(N0)
    inv = {u: pow(u, -1, p) for u in range(1, p)}
    for u in range(1, p):
        for i in range(p):
            for a in range(a2):
                t = Y(u, i + u * (a // p)); N[a, Y(u, i), t] = N[Y(u, i), a, t] = 1
            for X in range(a2, r0):
                for k in range(p): N[X, Y(u, i), Y(u, k)] = N[Y(u, i), X, Y(u, k)] = 1
            for j in range(p):
                # y_{u,i} y_{-u,j}
                for a in range(a2):
                    if (j + u * (a // p) - i) % p == 0: N[Y(u, i), Y(-u, j), a] = 1
                for X in range(a2, r0): N[Y(u, i), Y(-u, j), X] = 1
    for u in range(1, p):
        for v in range(1, p):
            w = (-u - v) % p
            if w == 0: continue
            key = tuple(sorted((u, v, w)))
            g = G[key]
            for i in range(p):
                for j in range(p):
                    for k in range(p):
                        L = (i * inv[u] + j * inv[v] + k * inv[w]) % p
                        # coefficient of y_{w,k}^* = y_{-w,k} in y_{u,i} y_{v,j}
                        N[Y(u, i), Y(v, j), Y(-w, k)] = g[L]
    dual = list(dual0) + [Y(-u, i) for u in range(1, p) for i in range(p)]
    return N, dual

PRE = []
def fast_check(N, dual):
    n = N.shape[0]
    if not np.array_equal(N, N.transpose(1, 0, 2)): return 'comm'
    if not np.array_equal(N[0], np.eye(n, dtype=N.dtype)): return 'unit'
    du = np.array(dual)
    if not np.array_equal(N[:, :, 0], (np.arange(n)[None, :] == du[:, None]).astype(N.dtype)): return 'dual'
    # Frobenius N_ij^k = N_{i* k}^j
    if not np.array_equal(N, N[du][:, :, :].transpose(0, 2, 1)[:, :, :]): return 'frob'
    r0 = n - (len(dual) - 0)  # placeholder
    for i in PRE:
        lhs = np.einsum('js,skl->jkl', N[i], N); rhs = np.einsum('jks,sl->jkl', N, N[i])
        if not np.array_equal(lhs, rhs): return 'assoc'
    lhs = np.einsum('ijs,skl->ijkl', N, N)
    rhs = np.einsum('jks,isl->ijkl', N, N)
    if not np.array_equal(lhs, rhs): return 'assoc'
    return 'ok'

def krein_np(N):
    n = N.shape[0]
    L = N.transpose(0, 2, 1).astype(float)  # L[i][k][j] = N_ij^k
    rng = np.random.default_rng(5)
    M = np.tensordot(rng.normal(size=n), L, axes=1)
    w, V = np.linalg.eig(M)
    ch = np.array([[(L[i] @ V[:, c])[np.argmax(abs(V[:, c]))] / V[np.argmax(abs(V[:, c])), c] for i in range(n)] for c in range(n)])
    fp = ch[np.argmax(ch.real.sum(axis=1))].real
    nk = (abs(ch) ** 2).sum(axis=1)
    P = np.einsum('il,jl,kl->ijk', ch, ch, np.conj(ch) / fp[None, :]) / nk[None, None, :]
    return P

if __name__ == '__main__':
    p = int(sys.argv[1])
    keys = sorted({tuple(sorted((u, v, (-u - v) % p))) for u in range(1, p) for v in range(1, p) if (u + v) % p})
    # conjugate pairs: G_{-key}(L) = G_key(-L)
    reps = []
    for k in keys:
        kc = tuple(sorted((-x) % p for x in k))
        if kc not in reps: reps.append(k)
    print('multisets', keys, 'independent', reps, flush=True)
    funcs = list(comps(p, p))
    stats = {}
    for choice in itertools.product(funcs, repeat=len(reps)):
        G = {}
        ok = True
        for k, g in zip(reps, choice):
            kc = tuple(sorted((-x) % p for x in k))
            gc = tuple(g[(-L) % p] for L in range(p))
            if kc in G and G[kc] != gc: ok = False
            G[k] = g; G[kc] = gc if kc != k else g
            if kc == k and gc != g: ok = False
        if not ok: continue
        N, dual = build(p, G)
        r0p = p * p + p - 1
        PRE[:] = [r0p + (u - 1) * p for u in range(1, p)]
        r = fast_check(N, dual)
        stats[r] = stats.get(r, 0) + 1
        if r == 'ok':
            P = krein_np(N)
            mn = P.real.min(); mi = abs(P.imag).max()
            tag = 'NON-RN' if (mn < -1e-8 or mi > 1e-8) else 'RN'
            stats[tag] = stats.get(tag, 0) + 1
            print('ring', choice, tag, 'min %.6f im %.1e' % (mn, mi), flush=True)
    print(stats)
