"""A small analogue with two trials. Parameters illustrate the logic only."""
from itertools import product, combinations
from fractions import Fraction


def mask(indices):
    return sum(1 << i for i in indices)


def subset(x, y):
    return x & y == x


m, N, a, b = 4, 8, 2, 3
band = {s for s in range(1 << m) if a <= s.bit_count() <= b}
all_data = (1 << N) - 1
trials = {}
terms = [(15, 0), (1, all_data)]
for s in sorted(band):
    order = [(s+(2*s+1)*j) % N for j in range(N)]
    assert len(set(order)) == N
    groups = [order[i:i+2] for i in range(0, N, 2)]
    trials[s] = [groups[:2], groups[2:]]
    for trial in trials[s]:
        terms += [(s, mask(choice)) for choice in product(*trial)]


def succeeds(s, y):
    return any(all(mask(g) & y for g in trial) for trial in trials[s])


checks = 0
for h, y in product(range(1 << m), range(1 << N)):
    explicit = any(subset(s, h) and subset(z, y) for s, z in terms)
    direct = (h.bit_count() > b or (subset(1, h) and y == all_data) or
              any(subset(s, h) and succeeds(s, y) for s in band))
    assert bool(direct) == explicit
    checks += 1
print("DNF expansion checks:", checks)
for h in band:
    failures = sum(not succeeds(h, y) for y in range(1 << N))
    assert Fraction(failures, 1 << N) == (1 - (1-Fraction(1, 4))**2)**2

prefixes = 0
for size in range(4):
    for D in combinations(range(N), size):
        known = mask(D)
        covered = {s for s in band if succeeds(s, known)}
        for h in band:
            if not any(subset(s, h) for s in covered):
                assert not any(subset(s, h) and subset(z, known) for s, z in terms)
        prefixes += 1
print("Data prefixes of size at most three:", prefixes)
