# (c) 2026 Vlad-Andrei Pomirleanu
"""Fixed graph series. A rejection sampler avoids a quadratic shuffled list."""

import numpy as np
from scaledata import make as legacy, node_features


def topology(n, rng):
    segments = []
    i = int(rng.integers(1,3))
    while i < n:
        length = int(rng.integers(10,17))
        if i + length > n - 1:
            break
        segments.append((i,i+length))
        i += length + int(rng.integers(3,6))
    count = len(segments)
    if count < 10:
        raise ValueError("Insufficient segments")
    pairs, stack, chords = [], [], []
    for j in range(count):
        if stack and rng.random() < .5:
            pairs.append((stack.pop(),j))
        elif rng.random() < .6:
            stack.append(j)
    for a,b in pairs:
        (l,h),(r,s) = segments[a],segments[b]
        chords.extend((l+t,s-1-t) for t in range(1,min(h-l,s-r)-1))

    used = set(pairs)
    nc = int(rng.integers(2,5))
    contacts = []
    # Uniform ordered samples without replacement from admissible unordered pairs.
    # A rejected load-constrained pair is still a candidate in the second set.
    reserve, contacts_pending = [], []
    for _ in range(2):
        take, degree = [], {}
        while len(take)<nc:
            if reserve:
                a,b = reserve.pop(0)
            else:
                a,b = sorted(map(int,rng.integers(0,count,2)))
            if b-a < 2 or (a,b) in used:
                continue
            if max(degree.get(a,0), degree.get(b,0))>=2:
                if not contacts:
                    used.add((a,b))
                    contacts_pending.append((a,b))
                continue
            take.append((a,b))
            used.add((a,b))
            degree[a] = degree.get(a,0)+1
            degree[b] = degree.get(b,0)+1
        contacts.append(take)
        if len(contacts)==1:
            reserve = contacts_pending
            used.difference_update(reserve)
    return dict(N=n, segs=segments, seg_pairs=pairs, chords=np.asarray(chords, np.int32).reshape(-1,2),
                contacts=contacts)


def make(n):
    if n <= 32768:
        return legacy(n)
    rng = np.random.default_rng([77,n,0])
    topo = topology(n,rng)
    field = rng.standard_normal((64,n,4),dtype=np.float32)
    for i,j in topo["segs"]:
        field[:,i:j] += np.float32(.5)*rng.standard_normal((64,1,4),dtype=np.float32)
    for pairs in (topo["seg_pairs"],topo["contacts"][0]):
        for a,b in pairs:
            v = np.float32(.6)*rng.standard_normal((64,1,4),dtype=np.float32)
            for k in (a,b):
                i,j = topo["segs"][k]
                field[:,i:j] += v
    return dict(N=n,feats=node_features(topo),M=field,chords=topo["chords"])

