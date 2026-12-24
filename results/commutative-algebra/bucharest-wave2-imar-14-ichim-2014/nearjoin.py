# Random perturbations of joins of discrete sets (the shape of the n=10 counterexample), printed as Alexander duals
# D = G^dual for `sdm batch`.  Usage: python -I nearjoin.py n count seed
import sys, random, itertools
n, cnt, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
full = (1 << n) - 1
def closure(fs):
    S = set()
    for f in fs:
        s = f
        while True:
            S.add(s)
            if s == 0: break
            s = (s - 1) & f
    return S
out = 0
while out < cnt:
    r = rng.choice([2, 3, 3, 3, 4])
    cuts = sorted(rng.sample(range(1, n), r - 1)); sizes = [b - a for a, b in zip([0] + cuts, cuts + [n])]
    perm = list(range(n)); rng.shuffle(perm); blocks = []; i = 0
    for s in sizes: blocks.append(perm[i:i + s]); i += s
    facets = [sum(1 << v for v in choice) for choice in itertools.product(*blocks)]
    G = closure(facets)
    for _ in range(rng.randint(0, 4)):  # remove a random face and everything above it
        cand = [T for T in G if T]; T = rng.choice(cand); G = set(x for x in G if x & T != T)
    for _ in range(rng.randint(0, 4)):  # add a random small set with its subsets
        T = 0
        while bin(T).count("1") < rng.randint(1, 3): T |= 1 << rng.randrange(n)
        G |= closure([T])
    if full in G or not G: continue
    D = [full & ~T for T in range(1 << n) if T not in G]; Ds = set(D)
    fac = [T for T in D if not any((T | 1 << v) in Ds for v in range(n) if not T >> v & 1)]
    print(n, " ".join("%x" % f for f in fac)); out += 1
