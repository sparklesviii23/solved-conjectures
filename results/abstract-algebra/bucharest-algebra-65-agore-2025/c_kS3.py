"""Hopf braces on the commutative, non-cocommutative Hopf algebra H = k^{S3}.

Work in the dual H* = kS3 (algebra) whose coalgebra side carries the two products of H.
Any Hopf structure on the coalgebra k^{S3} with the same unit is (H, o_phi),
   u o v = phi(phi^{-1}u . phi^{-1}v),  phi^* = algebra automorphism of kS3 fixing the augmentation,
i.e. phi^* = Ad(P) on the 2-dim block of kS3 = k ⊕ k ⊕ M2(k).
We build H in the dual basis of the group basis (delta functions) and test the brace identity.
"""
import itertools
import sympy as sp
import numpy as np
from c_engine import Brace

G = list(itertools.permutations(range(3)))
mul = lambda a, b: tuple(a[b[i]] for i in range(3))
inv = lambda a: tuple(sorted(range(3), key=lambda i: a[i]))
gi = {g: i for i, g in enumerate(G)}
n = 6


def sgn(p):
    s = 1
    for i in range(3):
        for j in range(i + 1, 3):
            if p[i] > p[j]:
                s = -s
    return s


# 2-dim irreducible rep of S3 (integer matrices): permutation rep on {x in Z^3: sum = 0}, basis e0-e1, e1-e2
def perm_matrix(p):
    M = sp.zeros(3, 3)
    for i in range(3):
        M[p[i], i] = 1
    return M


Bm = sp.Matrix([[1, 0], [-1, 1], [0, -1]])
Bpinv = (Bm.T * Bm).inv() * Bm.T
rho2 = {g: Bpinv * perm_matrix(g) * Bm for g in G}

# Wedderburn: kS3 -> k ⊕ k ⊕ M2 ; basis of target: [triv, sgn, m11, m12, m21, m22]
W = sp.zeros(6, 6)
for g in G:
    col = [1, sgn(g)] + list(rho2[g])
    for r in range(6):
        W[r, gi[g]] = col[r]
Winv = W.inv()


def ad_auto(P):
    """matrix (in group basis of kS3) of the algebra automorphism  id ⊕ id ⊕ Ad(P)"""
    Pi = P.inv()
    A = sp.zeros(6, 6)
    A[0, 0] = 1; A[1, 1] = 1
    # on M2: X -> P X P^{-1}; vec(X) row-major [x11,x12,x21,x22]
    for c in range(4):
        E = sp.zeros(2, 2); E[c // 2, c % 2] = 1
        Y = P * E * Pi
        for r in range(4):
            A[2 + r, 2 + c] = Y[r // 2, r % 2]
    return Winv * A * W


def brace_from(Pmat):
    """H = k^{S3} with basis delta_g; Delta delta_g = sum_{ab=g} delta_a ⊗ delta_b; product pointwise."""
    MD = [[({i: 1} if i == j else {}) for j in range(n)] for i in range(n)]
    DEL = []
    for g in G:
        DEL.append({(gi[a], gi[mul(inv(a), g)]): 1 for a in G})
    S = [{gi[inv(g)]: 1} for g in G]
    # phi on H is the transpose of phi^* on kS3 (phi = (phi^*)^T in dual bases)
    Fst = ad_auto(Pmat)
    phi = Fst.T
    phii = phi.inv()
    MC = [[{} for _ in range(n)] for _ in range(n)]
    for i, j in itertools.product(range(n), repeat=2):
        u = phii[:, i]; v = phii[:, j]
        w = sp.Matrix([u[k] * v[k] for k in range(n)])
        r = phi * w
        MC[i][j] = {k: sp.nsimplify(r[k]) for k in range(n) if r[k] != 0}
    return Brace(n, MD, MC, DEL, S, ['d' + ''.join(map(str, g)) for g in G])


if __name__ == '__main__':
    for P in [sp.Matrix([[1, 1], [0, 1]]), sp.Matrix([[2, 0], [0, 1]]), sp.Matrix([[1, 0], [1, 1]]),
              sp.Matrix([[0, 1], [1, 0]]), sp.Matrix([[1, 2], [3, 5]])]:
        B = brace_from(P)
        print(P.tolist(), B.check())
