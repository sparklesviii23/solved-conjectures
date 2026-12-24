"""Certificate for proof_reflect.md, Theorem 1.

The Coalg-product L = B1 ⊓ B2 of two finite-dimensional Hopf braces, with the two
Hopf structures induced from the factors, does NOT satisfy the brace identity.

B1 = trivial brace on H4* (a∘b = ab),  B2 = op brace on H4* (a∘b = ba),
H4 = Sweedler's 4-dim Hopf algebra <g,x | g^2=1, x^2=0, xg=-gx>.

Dual model: L = A°, A = B1* * B2* = H4 * H4 (free product of algebras).
On A:  Delta_dot = algebra map extending the coproduct of H4 on both copies,
       Delta_circ = Delta on copy 1, Delta^cop on copy 2 (dual of ∘),
       S = anti-algebra map extending S of H4 on both copies.
Brace identity in L  <=>  Lam(phi) = R(phi) modulo the annihilator of (A°)^{⊗3}, where
       Lam(phi) = phi^1 ⊗ phi^2_(1) ⊗ phi^2_(2)                       (algebra map)
       R(phi)   = phi_(1)^1 S(phi_(2)) phi_(3)^1 ⊗ phi_(1)^2 ⊗ phi_(3)^2.
An algebra map rho: A -> End(V), V finite-dim, is a pair of H4-modules on one space.
If (rho⊗rho⊗rho)(R(phi) - Lam(phi)) != 0, there are matrix coefficients a,b,c in A°
(functionals mu∘rho) with <a⊗b⊗c, R(phi)-Lam(phi)> != 0, i.e. the brace defect
D(a,b,c) = a∘(bc) - (a_1∘b)S(a_2)(a_3∘c) is nonzero in L.
Exact integer arithmetic throughout.
"""
import itertools


# ---- tiny exact matrix helpers (pure Python, no dependencies) ---------------------------
class M:
    def __init__(self, rows):
        self.r = [list(x) for x in rows]
        self.shape = (len(self.r), len(self.r[0]))
    @staticmethod
    def eye(n):
        return M([[1 if i == j else 0 for j in range(n)] for i in range(n)])
    @staticmethod
    def zeros(n):
        return M([[0] * n for _ in range(n)])
    def dot(self, o):
        n, k, m = self.shape[0], self.shape[1], o.shape[1]
        return M([[sum(self.r[i][t] * o.r[t][j] for t in range(k)) for j in range(m)] for i in range(n)])
    def __add__(self, o):
        if isinstance(o, int) and o == 0:
            return self
        return M([[a + b for a, b in zip(x, y)] for x, y in zip(self.r, o.r)])
    __radd__ = __add__
    def __sub__(self, o):
        return M([[a - b for a, b in zip(x, y)] for x, y in zip(self.r, o.r)])
    def __rmul__(self, c):
        return M([[c * a for a in x] for x in self.r])
    def __neg__(self):
        return (-1) * self
    def __eq__(self, o):
        return self.r == o.r
    def nnz(self):
        return sum(1 for x in self.r for a in x if a != 0)


def kron(a, b):
    n, m = a.shape[0], b.shape[0]
    return M([[a.r[i // m][j // m] * b.r[i % m][j % m] for j in range(n * m)] for i in range(n * m)])

# ---- Sweedler H4, basis 0=1, 1=g, 2=x, 3=gx --------------------------------------------
DELTA = {0: [(1, 0, 0)], 1: [(1, 1, 1)], 2: [(1, 2, 0), (1, 1, 2)], 3: [(1, 3, 1), (1, 0, 3)]}
ANTI = {0: [(1, 0)], 1: [(1, 1)], 2: [(-1, 3)], 3: [(1, 2)]}


def delta_circ(copy, b):
    if copy == 1:
        return DELTA[b]
    return [(c, q, p) for (c, p, q) in DELTA[b]]  # copy 2: cop


def delta2(b):
    """(Delta ⊗ id) Delta."""
    out = []
    for c, p, q in DELTA[b]:
        for c2, p1, p2 in DELTA[p]:
            out.append((c * c2, p1, p2, q))
    return out


def rep(G, X):
    I = M.eye(G.shape[0])
    return [I, G, X, G.dot(X)]


def check_h4(R):
    I, G, X, GX = R
    assert G.dot(G) == I and X.dot(X) == M.zeros(I.shape[0]) and X.dot(G) == -G.dot(X)


def mat(rho, copy, b):
    return rho[copy][b]


def matS(rho, copy, b):
    return sum(c * rho[copy][q] for c, q in ANTI[b])


def kron3(a, b, c):
    return kron(kron(a, b), c)


def Lam_letter(rho, copy, b):
    out = M.zeros(rho[copy][0].shape[0] ** 3)
    for c, p, q in delta_circ(copy, b):
        for c2, q1, q2 in DELTA[q]:
            out = out + c * c2 * kron3(mat(rho, copy, p), mat(rho, copy, q1), mat(rho, copy, q2))
    return out


def Lam(rho, word):
    out = None
    for copy, b in word:
        m = Lam_letter(rho, copy, b)
        out = m if out is None else out.dot(m)
    return out


def R(rho, word):
    n = rho[1][0].shape[0]
    total = M.zeros(n ** 3)
    # Delta^(2) of the word = product of Delta^(2) of letters
    for choice in itertools.product(*[delta2(b) for (_, b) in word]):
        coef = 1
        for t in choice:
            coef *= t[0]
        u = [(word[i][0], choice[i][1]) for i in range(len(word))]
        v = [(word[i][0], choice[i][2]) for i in range(len(word))]
        w = [(word[i][0], choice[i][3]) for i in range(len(word))]
        # S(v): reversed product
        Sv = M.eye(n)
        for copy, b in reversed(v):
            Sv = Sv.dot(matS(rho, copy, b))
        # Delta_circ(u), Delta_circ(w) as lists of (coef, mat1, mat2)
        def dcirc(word_):
            terms = [(1, M.eye(n), M.eye(n))]
            for copy, b in word_:
                new = []
                for c0, m1, m2 in terms:
                    for c, p, q in delta_circ(copy, b):
                        new.append((c0 * c, m1.dot(mat(rho, copy, p)), m2.dot(mat(rho, copy, q))))
                terms = new
            return terms
        for cu, u1, u2 in dcirc(u):
            for cw, w1, w2 in dcirc(w):
                total = total + coef * cu * cw * kron3(u1.dot(Sv).dot(w1), u2, w2)
    return total


def main():
    G = M([[1, 0], [0, -1]])
    X = M([[0, 0], [1, 0]])
    P = M([[1, 1], [1, 2]])       # det 1
    Pi = M([[2, -1], [-1, 1]])
    rho = {1: rep(G, X), 2: rep(P.dot(G).dot(Pi), P.dot(X).dot(Pi))}
    check_h4(rho[1]); check_h4(rho[2])

    # sanity 1: brace identity holds on each factor (words inside one copy, length <= 2)
    for copy in (1, 2):
        for k in (1, 2):
            for bs in itertools.product(range(4), repeat=k):
                word = [(copy, b) for b in bs]
                assert R(rho, word) == Lam(rho, word), (copy, bs)
    print("sanity: brace identity holds on all words of length <=2 inside each copy")

    # sanity 2: Lam is multiplicative by construction; R agrees with Lam on mixed words?
    bad = []
    for b1, b2 in itertools.product(range(4), repeat=2):
        for word in ([(1, b1), (2, b2)], [(2, b2), (1, b1)]):
            Dm = R(rho, word) - Lam(rho, word)
            nz = Dm.nnz()
            if nz:
                bad.append((word, nz))
    names = ['1', 'g', 'x', 'gx']
    for word, nz in bad:
        print("defect != 0 on phi =", "*".join(f"{names[b]}_{c}" for c, b in word),
              f"({nz} nonzero entries of (rho^3)(R-Lam))")
    if bad:
        word = bad[0][0]
        Dm = R(rho, word) - Lam(rho, word)
        n = 2
        for r in range(n ** 3):
            for c in range(n ** 3):
                if Dm.r[r][c]:
                    i = (r // 4, (r // 2) % 2, r % 2); j = (c // 4, (c // 2) % 2, c % 2)
                    print("witness: a = rho_%d%d, b = rho_%d%d, c = rho_%d%d (matrix coefficients, 0-based),"
                          % (i[0], j[0], i[1], j[1], i[2], j[2]),
                          "<D(a,b,c), phi> =", Dm.r[r][c], "for phi =",
                          "*".join(f"{names[b]}_{cp}" for cp, b in word))
                    break
            else:
                continue
            break
    print("RESULT:", "brace identity FAILS in B1 ⊓ B2" if bad else "no defect found")


if __name__ == "__main__":
    main()
