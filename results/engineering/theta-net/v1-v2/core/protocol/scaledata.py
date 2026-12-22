# (c) 2026 Vlad-Andrei Pomirleanu
"""Reproducible sample fields. Vlad-Andrei Pomirleanu."""
import numpy as np
S_ENS,C_M=64,4
def make_topology(N, rng):
    while True:
        topo = _topology(N, rng)
        if min(len(c) for c in topo["contacts"]) >= 2:
            return topo


def _topology(N, rng):
    lo, hi = (8, 13) if N <= 64 else (10, 17)
    segs = []
    i = int(rng.integers(1, 3))
    while True:
        L = int(rng.integers(lo, hi))
        if i + L > N - 1:
            break
        segs.append((i, i + L))
        i += L + int(rng.integers(3, 6))
    n = len(segs)
    pairs, stack = [], []
    for s in range(n):
        if stack and rng.random() < 0.5 and s - stack[-1] >= 1:
            pairs.append((stack.pop(), s))
        elif rng.random() < 0.6:
            stack.append(s)
    chords = []
    for a, b in pairs:
        (sa, ea), (sb, eb) = segs[a], segs[b]
        m = min(ea - sa, eb - sb) - 2
        for p in range(1, m + 1):
            chords.append((sa + p, eb - 1 - p))
    paired = {frozenset(p) for p in pairs}
    cand = [(a, b) for a in range(n) for b in range(a + 2, n) if frozenset((a, b)) not in paired]
    rng.shuffle(cand)
    nc = int(rng.integers(2, 5))
    sets, used = [], set()
    for _ in range(2):
        cs, load = [], {}
        for a, b in cand:
            if (a, b) in used or load.get(a, 0) >= 2 or load.get(b, 0) >= 2:
                continue
            cs.append((a, b))
            load[a] = load.get(a, 0) + 1
            load[b] = load.get(b, 0) + 1
            if len(cs) == nc:
                break
        used |= set(cs)
        sets.append(cs)
    return dict(N=N, segs=segs, seg_pairs=pairs, chords=np.array(chords, np.int64).reshape(-1, 2),
                contacts=sets)
def node_features(topo):
    N = topo["N"]
    i = np.arange(N)
    f = []
    for P in (4, 8, 16, 32, 64, 128):
        f += [np.sin(2 * np.pi * i / P), np.cos(2 * np.pi * i / P)]
    seg_of = -np.ones(N, np.int64)
    pos = np.zeros(N)
    slen = np.zeros(N)
    bnd = np.zeros(N)
    for s, (a, b) in enumerate(topo["segs"]):
        seg_of[a:b] = s
        pos[a:b] = (np.arange(b - a) + 0.5) / (b - a)
        slen[a:b] = (b - a) / 16.0
        bnd[a:b] = np.minimum(np.arange(b - a), np.arange(b - a)[::-1]) / 8.0
    partner = np.zeros(N)
    has = np.zeros(N)
    for a, b in topo["chords"]:
        partner[a], partner[b] = (b - a) / N, (a - b) / N
        has[a] = has[b] = 1.0
    f += [i / N, (seg_of >= 0).astype(float), has, pos, slen, np.full(N, np.log(N) / 6.0), partner, bnd]
    return np.stack(f, 1).astype(np.float32)


def ensemble(topo, v, rng, S=S_ENS, c=C_M):
    N = topo["N"]
    M = rng.normal(size=(S, N, c))
    for a, b in topo["segs"]:
        M[:, a:b] += 0.5 * rng.normal(size=(S, 1, c))
    for groups, amp in ((topo["seg_pairs"], 0.6), (topo["contacts"][v], 0.6)):
        for p, q in groups:
            u = amp * rng.normal(size=(S, 1, c))
            (sa, ea), (sb, eb) = topo["segs"][p], topo["segs"][q]
            M[:, sa:ea] += u
            M[:, sb:eb] += u
    return M.astype(np.float32)


def make(n):
 rng=np.random.default_rng([77,n,0])
 topo=make_topology(n,rng)
 return dict(N=n,feats=node_features(topo),M=ensemble(topo,0,rng),chords=topo['chords'])
