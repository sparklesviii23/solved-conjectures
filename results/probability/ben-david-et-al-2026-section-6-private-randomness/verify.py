"""Check the directed-cut example and the finite lower-bound counts."""

from fractions import Fraction
from itertools import combinations, product


def cuts(vertices, r):
    return [frozenset(s) for t in range(r + 1) for s in combinations(vertices, t)]


def blocked(parents, S):
    out = set()
    for i, ps in enumerate(parents):
        if i in S or ps and all(p in out for p in ps):
            out.add(i)
    return out


def check_lists():
    base = [(), (), (), (0, 1), (1, 2), (0, 2), (3, 4), (3, 5), (4, 5), (6, 7), (8, 9)]
    size = len(base)
    options = cuts(range(size), 2)
    trials = populations = 0
    for A, B in combinations(options, 2):
        good = blocked(base, A) & blocked(base, B)
        if not good:
            continue
        W = sorted((A | B) & good)
        assert W
        graph = base.copy()
        roots = []
        for _ in range(4):
            graph.append((W[0],))
            for u in W[1:]:
                graph.append((len(graph) - 1, u))
            roots.append(len(graph) - 1)
        for X in (A, B):
            assert set(roots) <= blocked(graph, X)
        for S in cuts(range(len(graph)), 2):
            lost = blocked(graph, S)
            if set(W) <= lost:
                assert good <= lost
            if not good <= lost:
                assert len(lost.intersection(roots)) <= 2
                trials += 1
        populations += 1
    print(populations, "consistent supports tested with", trials, "outside cuts")


def check_lower():
    runs = 0
    for eps in (Fraction(1, 2), Fraction(1, 3), Fraction(2, 7), Fraction(4, 5)):
        t = (eps.denominator - 1) // eps.numerator
        mass = (eps + 1 / Fraction(t)) / 2
        for r in range(1, 4):
            for m in (1, 2, 4, 8):
                for out in product(range(3), repeat=m):
                    S = {
                        frozenset(out[i : min(i + r, m)])
                        for i in range(0, min(m, r * t), r)
                    }
                    assert len(S) * mass < 1 and all(
                        len(a) <= r and 3 not in a for a in S
                    )
                    fail = sum(sum(mass for a in S if i in a) > eps for i in out)
                    assert fail >= min(m, r * t)
                    runs += 1
    print(runs, "output lists checked for the all-identical sample obstruction")


if __name__ == "__main__":
    check_lists()
    check_lower()
