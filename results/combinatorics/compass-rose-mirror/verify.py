"""Small-size replay of necessary symmetry invariants; see PROOF.md."""
from itertools import permutations, product

D = [(0,1),(1,1),(1,0),(1,-1),(0,-1),(-1,-1),(-1,0),(-1,1)]
MIRROR = tuple(D.index((dc,dr)) for dr,dc in D)
for n in (3,5,7,9):
    def rays(x):
        r,c = x
        return tuple(sum(0 <= r+k*dr < n and 0 <= c+k*dc < n
                         for k in range(1,n)) for dr,dc in D)
    profiles = [rays(x) for x in product(range(n),repeat=2)]
    target = sorted(profiles)
    root = profiles[0]
    accepted = []
    for p in permutations(range(8)):
        if tuple(root[i] for i in p) != root:
            continue
        if sorted(tuple(r[i] for i in p) for r in profiles) == target:
            accepted.append(p)
    assert set(accepted) == {tuple(range(8)), MIRROR}
    print(f'{n}×{n}: 2 of 40320 arrow relabelings survive')
