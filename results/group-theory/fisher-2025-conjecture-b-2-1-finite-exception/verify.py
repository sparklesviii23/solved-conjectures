"""Check the cyclic examples. The target of a homomorphism has no torsion."""


def generated(n, a):
    h = {0}
    b = a % n
    while b not in h:
        h.add(b)
        b = (b + a) % n
    return frozenset(h)


count = 0
for n in range(1, 65):
    assert len(generated(n, 1)) == n
    subgroups = {generated(n, a) for a in range(n)}
    assert frozenset({0}) in subgroups
    assert {len(h) for h in subgroups} == {d for d in range(1, n + 1) if n % d == 0}
    for h in subgroups:
        # Every element is annihilated by |H|. Its image in Z is zero.
        assert all((len(h) * x) % n == 0 for x in h)
        count += 1
print(f"64 finite cyclic groups, {count} subgroups, all annihilation checks passed.")
