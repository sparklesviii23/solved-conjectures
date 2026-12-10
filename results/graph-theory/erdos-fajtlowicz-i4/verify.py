"""Exact fixture for balanced blow-up; not an enumeration proof of the theorem."""
from itertools import combinations


def adjacent(u, v):
    return (u - v) % 5 in (1, 4)


def independent(vertices, relation):
    return all(not relation(u, v) for u, v in combinations(vertices, 2))


def replay():
    core, singleton_count, alpha = (0, 1, 2), 2, 2
    assert independent((0, 2), adjacent) and not independent(core, adjacent)
    checks = 0
    for n in range(5, 21):
        vertices = list(range(n))

        def projection(x):
            return x % 3 if x < n - 2 else x - (n - 2) + 3

        def edge(u, v):
            return adjacent(projection(u), projection(v))

        sizes = [sum(projection(x) == j for x in vertices) for j in range(5)]
        assert sizes[3:] == [1, 1] and min(sizes) >= 1
        assert max(sizes[:3]) - min(sizes[:3]) <= 1
        assert all(not (edge(a, b) and edge(a, c) and edge(b, c))
                   for a, b, c in combinations(vertices, 3))
        cap = (n - singleton_count + len(core) - 1) // len(core)
        assert max(sum(edge(u, v) for v in vertices) for u in vertices) <= alpha * cap + singleton_count
        for size in range(1, 5):
            for subset in combinations(vertices, size):
                if not independent(subset, edge):
                    continue
                image = {projection(x) for x in subset}
                base = next(y for y in range(5) if all(adjacent(y, x) for x in image))
                lift = next(y for y in vertices if projection(y) == base)
                assert lift not in subset and all(edge(lift, x) for x in subset)
                checks += 1
    assert checks == 4551
    print(f"PASS: orders 5–20, {checks} independent-set witness lifts and all degree bounds.")


if __name__ == "__main__":
    replay()
