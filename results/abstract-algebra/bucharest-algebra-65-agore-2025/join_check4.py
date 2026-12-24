"""Join test, 4-dim slot representations, screened by random exact contraction.
See join_check.py for the setup.  A nonzero contraction is a certificate of a nonzero defect."""
import itertools, random, sys
import join_check as J
from reflect_check import M, kron

random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
I2, Z2, G, X = J.I2, J.Z2, J.G, J.X
STD, TRIV = J.STD, J.TRIV

def k(a, b):
    return [kron(x, y) for x, y in zip(a, b)]

STD_L = k(STD, [I2] * 4)       # std on first tensor factor (other factor: identity)
STD_R = k([I2] * 4, STD)       # std on second tensor factor
TRIV4 = k(TRIV, TRIV)
# note k() pairs basis elements componentwise: [I,G,X,GX] ⊗ [I,I,I,I] is a valid H4 rep.

def tens2(t0, t1):
    return {t: (STD_L if t == t0 else STD_R if t == t1 else TRIV4) for t in J.TYPES}

def diag2():
    return {t: (STD_L if t[0] == 'a' else STD_R) for t in J.TYPES}

REPS = {('tens', t0, t1): tens2(t0, t1) for t0, t1 in itertools.permutations(J.TYPES, 2)}
REPS[('diag',)] = diag2()

def tr(A, B):
    n = A.shape[0]
    return sum(A.r[i][j] * B.r[j][i] for i in range(n) for j in range(n))

def screen(r1, r2, r3, word, mus):
    def ev(terms):
        return sum(c * tr(mus[0], A) * tr(mus[1], B) * tr(mus[2], C) for c, A, B, C in terms)
    # patch identity size
    return ev(triples_R(r1, r2, r3, word)) - ev(triples_Lam(r1, r2, r3, word))

# 4-dim versions of the triple builders
def triples_Lam(r1, r2, r3, word):
    terms = [(1, M.eye(4), M.eye(4), M.eye(4))]
    for t, b in word:
        new = []
        for c, p, q in J.dcirc_letter(t, b):
            for c2, q1, q2 in J.DELTA[q]:
                for c0, A_, B_, C_ in terms:
                    new.append((c0 * c * c2, A_.dot(r1[t][p]), B_.dot(r2[t][q1]), C_.dot(r3[t][q2])))
        terms = new
    return terms

def triples_R(r1, r2, r3, word):
    out = []
    for choice in itertools.product(*[J.delta2(b) for (_, b) in word]):
        coef = 1
        for ch in choice:
            coef *= ch[0]
        u = [(word[i][0], choice[i][1]) for i in range(len(word))]
        v = [(word[i][0], choice[i][2]) for i in range(len(word))]
        w = [(word[i][0], choice[i][3]) for i in range(len(word))]
        Sv = M.eye(4)
        for t, b in reversed(v):
            Sv = Sv.dot(sum((c * r1[t][q] for c, q in J.ANTI[b]), M.zeros(4)))
        def dc(wd, ra, rb):
            terms = [(1, M.eye(4), M.eye(4))]
            for t, b in wd:
                terms = [(c0 * c, m1.dot(ra[t][p]), m2.dot(rb[t][q]))
                         for c0, m1, m2 in terms for c, p, q in J.dcirc_letter(t, b)]
            return terms
        for cu, u1, u2 in dc(u, r1, r2):
            for cw, w1, w2 in dc(w, r1, r3):
                out.append((coef * cu * cw, u1.dot(Sv).dot(w1), u2, w2))
    return out

def main():
    maxlen = int(sys.argv[1]) if len(sys.argv) > 1 else 2
    letters = [(t, b) for t in J.TYPES for b in (1, 2, 3)]
    names = ['1', 'g', 'x', 'gx']
    mus = [M([[random.randint(-5, 5) for _ in range(4)] for _ in range(4)]) for _ in range(3)]
    keys = list(REPS)
    hits = 0; uni = 0
    for k1, k2, k3 in itertools.product(keys, repeat=3):
        same = len({k1[0], k2[0], k3[0]}) == 1
        for L_ in range(2, maxlen + 1):
            for word in itertools.product(letters, repeat=L_):
                val = screen(REPS[k1], REPS[k2], REPS[k3], list(word), mus)
                if val:
                    if same:
                        uni += 1
                    else:
                        hits += 1
                        if hits <= 10:
                            print("HIT slots", k1, k2, k3, "phi =",
                                  "*".join(f"{names[b]}_{t}" for t, b in word), "value", val)
    print("uniform-kind hits (must be 0):", uni, " mixed hits:", hits)

if __name__ == "__main__":
    main()
