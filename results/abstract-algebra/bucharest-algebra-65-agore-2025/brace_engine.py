"""General engine: finite-dimensional 2-Hopf algebras from structure constants, and the
brace defect on the 2Halg product L = B ⊓ B (reform.md, Sections 4-5).

B: basis b_0..b_{n-1}, b_0 = 1.  Data (all exact integers / Fractions):
  dot[i][j], circ[i][j] : dict k -> coeff   (b_i·b_j, b_i∘b_j)
  cop[k]                : list of (coeff, i, j)   (Δ b_k)
  S[i]                  : dict k -> coeff   (S b_i, antipode of ·)
Dual algebra B* (dual basis e^k):  e^i e^j = sum_k c e^k over (c,i,j) in cop[k].
On A = B* * B* (letters (copy, k)):
  Δ_dot(e^k) = sum_{i,j} dot[i][j][k] e^i ⊗ e^j ; Δ_circ likewise; S*(e^k) = sum_i S[i][k] e^i.
Representations of B*: from a right B-comodule V (basis v_r, δ v_r = sum v_s ⊗ C[s][r]),
  e ⇀ v_r = sum_s e(C[s][r]) v_s.  Matrix coefficients lie in B.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np

BOUND = 2**50

class TwoHopf:
    def __init__(self, n, dot, circ, cop, S):
        self.n, self.dot, self.circ, self.cop, self.S = n, dot, circ, cop, S

    # ---- vector helpers on B
    def mul(self, table, u, v):
        out = {}
        for i, a in u.items():
            for j, b in v.items():
                for k, c in table[i][j].items():
                    out[k] = out.get(k, 0) + a * b * c
        return {k: c for k, c in out.items() if c != 0}

    def anti(self, u):
        out = {}
        for i, a in u.items():
            for k, c in self.S[i].items():
                out[k] = out.get(k, 0) + a * c
        return {k: c for k, c in out.items() if c != 0}

    def delta2(self, k):
        for (c1, i, j) in self.cop[k]:
            for (c2, p, q) in self.cop[j]:
                yield c1 * c2, i, p, q

    def check_brace(self):
        """Brace identity on all basis triples; returns number of failures."""
        bad = 0
        e = lambda i: {i: 1}
        for i, j, k in itertools.product(range(self.n), repeat=3):
            lhs = self.mul(self.circ, e(i), self.mul(self.dot, e(j), e(k)))
            rhs = {}
            for c, p, q, r in self.delta2(i):
                t = self.mul(self.dot, self.mul(self.dot, self.mul(self.circ, e(p), e(j)), self.anti(e(q))),
                             self.mul(self.circ, e(r), e(k)))
                for kk, v in t.items():
                    rhs[kk] = rhs.get(kk, 0) + c * v
            d = {kk: lhs.get(kk, 0) - rhs.get(kk, 0) for kk in set(lhs) | set(rhs)}
            if any(v != 0 for v in d.values()):
                bad += 1
        return bad

    def check_hopf(self, table, anti=None):
        """associativity, unit b_0, multiplicativity of Δ for a multiplication table."""
        n = self.n; e = lambda i: {i: 1}
        bad = 0
        for i, j, k in itertools.product(range(n), repeat=3):
            if self.mul(table, self.mul(table, e(i), e(j)), e(k)) != self.mul(table, e(i), self.mul(table, e(j), e(k))):
                bad += 1
        for i in range(n):
            if self.mul(table, e(0), e(i)) != e(i) or self.mul(table, e(i), e(0)) != e(i):
                bad += 1
        # Δ(b_i b_j) = Δ b_i Δ b_j
        def cop_vec(u):
            out = {}
            for k, a in u.items():
                for (c, p, q) in self.cop[k]:
                    out[(p, q)] = out.get((p, q), 0) + a * c
            return {k: v for k, v in out.items() if v != 0}
        for i, j in itertools.product(range(n), repeat=2):
            lhs = cop_vec(self.mul(table, e(i), e(j)))
            rhs = {}
            for (c1, p1, q1) in self.cop[i]:
                for (c2, p2, q2) in self.cop[j]:
                    for (pp, qq) in itertools.product(self.mul(table, e(p1), e(p2)).items(), self.mul(table, e(q1), e(q2)).items()):
                        key = (pp[0], qq[0]); rhs[key] = rhs.get(key, 0) + c1 * c2 * pp[1] * qq[1]
            rhs = {k: v for k, v in rhs.items() if v != 0}
            if lhs != rhs:
                bad += 1
        if anti is not None:  # m(S⊗id)Δ = εη
            for k in range(n):
                acc = {}
                for (c, p, q) in self.cop[k]:
                    for kk, v in self.mul(table, anti(e(p)), e(q)).items():
                        acc[kk] = acc.get(kk, 0) + c * v
                acc = {kk: v for kk, v in acc.items() if v != 0}
                epsk = self.counit(k)
                if acc != ({0: epsk} if epsk else {}):
                    bad += 1
        return bad

    def counit(self, k):
        # ε(b_k): from (ε⊗id)Δ = id
        for (c, i, j) in self.cop[k]:
            pass
        return self._eps[k]

def with_counit(B, eps):
    B._eps = eps
    return B

# ---------------------------------------------------------------------------------
class Model:
    """A = B* * B*; letters (copy, k)."""
    def __init__(self, B):
        self.B = B; n = B.n
        self.letters = [(c, k) for c in (1, 2) for k in range(n)]
        self.ddot = {k: [(B.dot[i][j][k], i, j) for i in range(n) for j in range(n) if B.dot[i][j].get(k, 0)] for k in range(n)}
        self.dcirc = {k: [(B.circ[i][j][k], i, j) for i in range(n) for j in range(n) if B.circ[i][j].get(k, 0)] for k in range(n)}
        self.sstar = {k: [(B.S[i][k], i) for i in range(n) if B.S[i].get(k, 0)] for k in range(n)}

    def comodule_rep(self, C):
        """C[s][r] : dict k->coeff (element of B).  Returns list over k of matrices of e^k."""
        d = len(C)
        mats = []
        for k in range(self.B.n):
            m = np.zeros((d, d), dtype=object); m[...] = 0
            for s in range(d):
                for r in range(d):
                    m[s, r] = C[s][r].get(k, 0)
            mats.append(m)
        return mats

    def diag(self, r):
        return {(c, k): r[k] for (c, k) in self.letters}

    def tens(self, r1, r2):
        n1, n2 = r1[0].shape[0], r2[0].shape[0]
        I1 = np.eye(n1, dtype=int).astype(object); I2 = np.eye(n2, dtype=int).astype(object)
        return {(c, k): (np.kron(r1[k], I2) if c == 1 else np.kron(I1, r2[k])).astype(object) for (c, k) in self.letters}

    def generic(self, r1, r2):
        return {(c, k): (r1 if c == 1 else r2)[k] for (c, k) in self.letters}

    def prod(self, R, Rp, which):
        tab = self.ddot if which == 'dot' else self.dcirc
        out = {}
        for (c, k) in self.letters:
            acc = np.zeros((R[(c, 0)].shape[0] * Rp[(c, 0)].shape[0],) * 2, dtype=object); acc[...] = 0
            for (v, i, j) in tab[k]:
                acc = acc + v * np.kron(R[(c, i)], Rp[(c, j)]).astype(object)
            out[(c, k)] = acc
        return out

    def antiT(self, R):
        out = {}
        for (c, k) in self.letters:
            acc = np.zeros(R[(c, 0)].shape, dtype=object); acc[...] = 0
            for (v, i) in self.sstar[k]:
                acc = acc + v * R[(c, i)]
            out[(c, k)] = acc.T.copy()
        return out

class Triple:
    def __init__(self, Mo, R1, R2, R3):
        self.Mo = Mo
        d = lambda R: R[Mo.letters[0]].shape[0]
        self.n = (d(R1), d(R2), d(R3))
        T = Mo.prod(R1, Mo.prod(R2, R3, 'dot'), 'circ')
        W = Mo.prod(Mo.prod(Mo.prod(R1, R2, 'circ'), Mo.antiT(R1), 'dot'), Mo.prod(R1, R3, 'circ'), 'dot')
        conv = lambda R: {L: np.array(R[L], dtype=np.int64) for L in R}
        self.T, self.W = conv(T), conv(W)

    def mats(self, word):
        n1, n2, n3 = self.n
        a = np.eye(n1 * n2 * n3, dtype=np.int64); b = np.eye(self.W[self.Mo.letters[0]].shape[0], dtype=np.int64)
        for L in word:
            a = a @ self.T[L]; b = b @ self.W[L]
        assert np.abs(a).max() < BOUND and np.abs(b).max() < BOUND
        return a, b

    def contract(self, Wm):
        n1, n2, n3 = self.n
        Wt = Wm.reshape(n1, n2, n1, n1, n3, n1, n2, n1, n1, n3)
        out = np.zeros((n1, n2, n3, n1, n2, n3), dtype=np.int64)
        for u in range(n1):
            for v in range(n1):
                out += np.transpose(Wt[:, :, v, v, :, u, :, u, :, :], (0, 1, 2, 4, 3, 5))
        return out.reshape(n1 * n2 * n3, n1 * n2 * n3)

    def defect(self, word):
        a, b = self.mats(word)
        return a - self.contract(b)

def scan(Mo, name, R1, R2, R3, maxlen=2, letters=None):
    tr = Triple(Mo, R1, R2, R3)
    letters = letters or Mo.letters
    for ln in range(1, maxlen + 1):
        for w in itertools.product(letters, repeat=ln):
            d = tr.defect(w)
            if np.any(d):
                print(f'{name}: NONZERO at word {w}: nnz={int(np.count_nonzero(d))}, max|.|={int(np.abs(d).max())}', flush=True)
                return w, d
    print(f'{name}: zero on all words of length <= {maxlen}', flush=True)
    return None
