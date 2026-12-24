"""Join test with products in the first slot (reform.md, Section 5).

Setting (independent re-implementation of the model in proof_reflect.md):
  B = B1 ⊗ B2, B1 = trivial brace on H4*, B2 = op brace on H4*   (16-dim Hopf brace)
  L = B ⊓ B (2Halg product),  L = A°,  A = B* * B*  (free product), B* = H4_a ⊗ H4_b.
Letters of A: (copy, type, j), copy in {1,2}, type in {a,b}, j in {1,g,x,gx}.
  Delta_dot = Delta_H4 on every letter; Delta_circ = Delta_H4 on a-letters, Delta^cop on b-letters;
  S = S_H4 on every letter (anti-multiplicative on words).
A representation R of A (a matrix per letter, respecting the relations of each copy of B*)
gives matrix coefficients R_ij in L.  Products in L correspond to tensor representations:
  (R ·  R')(letter) = sum over Delta_dot(letter) R(p) ⊗ R'(q)
  (R ∘  R')(letter) = sum over Delta_circ(letter) R(p) ⊗ R'(q).
Brace defect on coefficients of (R1,R2,R3), evaluated at a word w of A:
  Lam(w) = (R1 ⊗ (R2·R3))(Delta_circ w)            [a∘(bc)]
  Rhs(w) = sum X(w1)_{(a b),(u b')} Y(w2)_{u v} Z(w3)_{(v c),(a' c')}
           with X = R1∘R2, Y = R1∘S, Z = R1∘R3, (w1,w2,w3) = Delta_dot^(2) w   [(a1∘b)S(a2)(a3∘c)]
Exact integer arithmetic (numpy object arrays of Python ints).
"""
import itertools, sys
import numpy as np

def M(rows):
    return np.array(rows, dtype=object)

I2 = M([[1, 0], [0, 1]]); Z2 = M([[0, 0], [0, 0]])
G = M([[1, 0], [0, -1]]); X = M([[0, 0], [1, 0]])
STD = [I2, G, X, G.dot(X)]          # H4 basis 1, g, x, gx
TRIV = [I2, I2, Z2, Z2]             # counit module (2 copies of trivial), keeps sizes uniform
ONE = [M([[1]]), M([[1]]), M([[0]]), M([[0]])]  # 1-dim counit module

# H4 coproduct and antipode on basis indices 0:1, 1:g, 2:x, 3:gx
DELTA = {0: [(1, 0, 0)], 1: [(1, 1, 1)], 2: [(1, 2, 0), (1, 1, 2)], 3: [(1, 3, 1), (1, 0, 3)]}
ANTI = {0: [(1, 0)], 1: [(1, 1)], 2: [(-1, 3)], 3: [(1, 2)]}

LETTERS = [(c, t, j) for c in (1, 2) for t in 'ab' for j in range(4)]

def d_dot(letter):
    c, t, j = letter
    return [(k, (c, t, p), (c, t, q)) for (k, p, q) in DELTA[j]]

def d_circ(letter):
    c, t, j = letter
    if t == 'a':
        return [(k, (c, t, p), (c, t, q)) for (k, p, q) in DELTA[j]]
    return [(k, (c, t, q), (c, t, p)) for (k, p, q) in DELTA[j]]

def s_letter(letter):
    c, t, j = letter
    return [(k, (c, t, q)) for (k, q) in ANTI[j]]

def kron(a, b):
    return np.kron(a, b).astype(object)

def eye(n):
    return np.eye(n, dtype=int).astype(object)

def dim(R):
    return R[LETTERS[0]].shape[0]

# ---- representations of A -------------------------------------------------------
def bstar_rep(ra, rb):
    """rep of B* = H4_a ⊗ H4_b on V_a ⊗ V_b (a and b commute)."""
    na, nb = ra[0].shape[0], rb[0].shape[0]
    return {'a': [kron(m, eye(nb)) for m in ra], 'b': [kron(eye(na), m) for m in rb]}

def diag_rep(r):
    """both copies act through the same B*-rep r: coefficients lie in E_diag."""
    return {(c, t, j): r[t][j] for (c, t, j) in LETTERS}

def tens_rep(r1, r2):
    """copy 1 on first factor, copy 2 on second factor (commuting): coefficients in E_tens."""
    n1, n2 = r1['a'][0].shape[0], r2['a'][0].shape[0]
    out = {}
    for (c, t, j) in LETTERS:
        out[(c, t, j)] = kron(r1[t][j], eye(n2)) if c == 1 else kron(eye(n1), r2[t][j])
    return out

def conj_rep(r, P, Pinv):
    return {t: [Pinv.dot(m).dot(P) for m in r[t]] for t in r}

def generic_rep(r1, r2):
    """independent copies: copy 1 via r1, copy 2 via r2 on the same space."""
    return {(c, t, j): (r1 if c == 1 else r2)[t][j] for (c, t, j) in LETTERS}

def prod_rep(R, Rp, delta):
    out = {}
    for L in LETTERS:
        acc = None
        for (k, p, q) in delta(L):
            term = k * kron(R[p], Rp[q])
            acc = term if acc is None else acc + term
        out[L] = acc
    return out

def anti_T(R1):
    """Y^T where Y = R1∘S is an anti-representation of A; Y^T is a representation."""
    out = {}
    for L in LETTERS:
        acc = None
        for (k, q) in s_letter(L):
            term = k * R1[q]
            acc = term if acc is None else acc + term
        out[L] = acc.T.copy()
    return out

# ---- defect (cached, int64 with overflow guard) ----------------------------------
BOUND = 2**50

def to_i64(R):
    return {L: np.array(R[L], dtype=np.int64) for L in R}

class Triple:
    def __init__(self, R1, R2, R3):
        self.n = (dim(R1), dim(R2), dim(R3))
        R23 = prod_rep(R2, R3, d_dot)
        self.T = to_i64(prod_rep(R1, R23, d_circ))
        Xr = prod_rep(R1, R2, d_circ); Yt = anti_T(R1); Zr = prod_rep(R1, R3, d_circ)
        self.W = to_i64(prod_rep(prod_rep(Xr, Yt, d_dot), Zr, d_dot))

    def mats(self, word):
        n1, n2, n3 = self.n
        a = np.eye(n1 * n2 * n3, dtype=np.int64)
        b = np.eye(self.W[LETTERS[0]].shape[0], dtype=np.int64)
        for L in word:
            a = a @ self.T[L]; b = b @ self.W[L]
            assert np.abs(a).max() < BOUND and np.abs(b).max() < BOUND
        return a, b

    def contract(self, Wm):
        n1, n2, n3 = self.n
        Wt = Wm.reshape(n1, n2, n1, n1, n3, n1, n2, n1, n1, n3)
        # axes: (a,b) | v | (v',c) || (u,b') | u' | (a',c')
        # need sum over u,v of Wt[a,b, v, v,c, u,b', u, a',c']
        out = np.einsum('abvvcubuxy->abcxuy', Wt.reshape(n1, n2, n1, n1, n3, n1, n2, n1, n1, n3)) if False else None
        out = np.zeros((n1, n2, n3, n1, n2, n3), dtype=np.int64)
        for u in range(n1):
            for v in range(n1):
                out += np.transpose(Wt[:, :, v, v, :, u, :, u, :, :], (0, 1, 2, 4, 3, 5))
        return out.reshape(n1 * n2 * n3, n1 * n2 * n3)

    def defect(self, word):
        a, b = self.mats(word)
        return a - self.contract(b)

def scan(name, R1, R2, R3, maxlen=2):
    tr = Triple(R1, R2, R3)
    for ln in range(1, maxlen + 1):
        for w in itertools.product(LETTERS, repeat=ln):
            d = tr.defect(w)
            if np.any(d):
                print(f'{name}: NONZERO at word {w}: nnz={int(np.count_nonzero(d))}, max|.|={int(np.abs(d).max())}')
                return w, d
    print(f'{name}: zero on all words of length <= {maxlen}')
    return None
