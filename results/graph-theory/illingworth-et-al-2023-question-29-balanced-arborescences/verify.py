"""Exact small checks for the cut constraints and the final two-colour choices."""

from itertools import product


def rooted(parents):
    for start in range(1, len(parents) + 1):
        v = start
        for _ in parents:
            if v == 0:
                break
            v = parents[v - 1]
        if v:
            return False
    return True


def test_pairs():
    trees = [p for p in product(range(4), repeat=3) if rooted(p)]
    assert len(trees) == 16
    groups = []
    for t1, t2 in product(trees, repeat=2):
        # The arcs in t1 and t2 have distinct indices even for equal parent lists.
        out = tuple(t1.count(v) + t2.count(v) for v in range(4))
        for mask in range(2, 16, 2):
            crossing = sum(
                (mask >> v) & 1 and not (mask >> u) & 1
                for t in (t1, t2)
                for v, u in enumerate(t, start=1)
            )
            assert crossing >= 2
        chosen = next(
            p
            for p in trees
            if all(a in (b, c) for a, b, c in zip(p, t1, t2))
            and all(p.count(v) <= (d + 1) // 2 + 2 for v, d in enumerate(out))
        )
        groups.append((out, chosen))
    tested = 0
    for (out1, red), (out2, blue) in product(groups, repeat=2):
        for v in range(4):
            d = out1[v] + out2[v]
            a, b = red.count(v), blue.count(v)
            final_red = min(d - b, max(a, d // 2))
            assert a <= final_red <= d - b and abs(2 * final_red - d) <= 5
        tested += 1
    print("Ordered four-tree inputs with four vertices and root 0:", tested)


def tail_cases(h, bound):
    count = 0
    for d in range(101):
        upper = min(d, (d + h - 1) // h + 2)
        for a in range(upper + 1):
            for b in range(min(upper, d - a) + 1):
                best = min(abs(2 * r - d) for r in range(a, d - b + 1))
                assert best == max(d % 2, 2 * a - d, 2 * b - d) <= bound
                count += 1
    print(f"h={h}: {count} local cases at degrees 0 to 100. Bound {bound}.")


if __name__ == "__main__":
    test_pairs()
    tail_cases(2, 5)
    tail_cases(4, 3)
