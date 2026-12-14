"""Count fibers directly from the geometric sum in a semidirect product."""
from collections import Counter
from itertools import product


def check(edges, m, killed):
    R = 31**m
    # In each factor, -1 is zero and other labels are projective lines.
    def lines(p):
        return [-1] + ([] if p in killed else list(range(p+1)))

    def fixed(i, j):
        return sum(1 << e for e, (x, y) in enumerate(edges)
                   if i in (-1, x) and j in (-1, y))

    hist = Counter()
    for i, j in product(lines(3), lines(5)):
        mask = fixed(i, j)
        targets = (1 if i < 0 else 2)*(1 if j < 0 else 4)
        order = (1 if i < 0 else 3)*(1 if j < 0 else 5)
        # For a given output projection, its preimages vary in killed factors.
        fibers = Counter()
        for u, v in product(range(9) if 3 in killed else [0],
                            range(25) if 5 in killed else [0]):
            a = (u-1)//2 if u else i
            b = (v-1)//4 if v else j
            # A zero geometric sum permits R inputs for zero output only.
            # On fixed source coordinates the sum equals t.
            zero = mask if 31 in killed else mask ^ fixed(a, b)
            fibers[zero] += R**bin(zero).count('1')
        for s in range(256):
            if s & ~mask or (s and 31 in killed):
                continue
            n = sum(value for z, value in fibers.items() if not z & s)
            copies = targets * R**(8-bin(mask).count('1'))*(R-1)**bin(s).count('1')
            hist[order*(31 if s else 1), n] += copies
    assert sum(n*c for (_, n), c in hist.items()) == 225*R**8
    return hist


cycle = [(i, j) for i in range(4) for j in (i, (i+1)%4)]
blocks = [(i, j) for i in range(4) for j in (i, i^1)]
for m in (1, 2):
    for bits in product([0, 1], repeat=3):
        killed = {p for p, flag in zip((3, 5, 31), bits) if flag}
        assert check(cycle, m, killed) == check(blocks, m, killed)
    print("m =", m, "all eight fiber histograms agree")
for edges, expected in [(cycle, 8), (blocks, 4)]:
    seen = {edges[0]}
    for _ in edges:
        seen.update({(x,y) for x,y in edges if any(x == i or y == j for i,j in seen)})
    assert len(seen) == expected
    print("Edges reachable from first edge:", len(seen))
