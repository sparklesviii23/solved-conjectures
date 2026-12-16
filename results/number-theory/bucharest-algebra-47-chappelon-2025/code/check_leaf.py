# Replay: python3 -I code/check_leaf.py
# Independent check of explicit leaves of the numerical semigroup tree with large type.
def info(gens, L=400):
    S = [False] * L; S[0] = True
    for x in range(1, L):
        S[x] = any(x >= a and S[x - a] for a in gens)
    F = max(x for x in range(L // 2) if not S[x])
    g = sum(1 for x in range(F + 1) if not S[x])
    nz = [x for x in range(1, L // 2) if S[x]]
    mingens = [x for x in nz if not any(S[y] and S[x - y] for y in range(1, x))]
    PF = [x for x in range(1, F + 1) if not S[x] and all(S[x + s] for s in nz if x + s < L)]
    leaf = all(a < F for a in mingens)     # no minimal generator larger than F
    return g, F, mingens, len(PF), leaf
def bound(g):
    q, r = divmod(g, 4)
    return {0: 2*q - 1, 1: 2*q - 1, 2: 2*q, 3: 2*q + 1}[r]
for gens in ([25, 26, 28, 30, 31] + list(range(38, 49)), [26, 27, 29, 31, 32] + list(range(39, 51))):
    g, F, mg, t, leaf = info(gens)
    print(f"genus {g}, Frobenius {F}, minimal generators {mg}, type {t}, leaf {leaf}, conjectured bound {bound(g)}, violates: {leaf and t > bound(g)}")
