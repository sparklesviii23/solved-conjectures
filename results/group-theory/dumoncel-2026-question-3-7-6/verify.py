"""Finite tests for the lamp metric and the two paths in the proof."""

from collections import deque
from itertools import product


def distance_test(q, width):
    states = list(product(range(q), repeat=width))
    off = (0,) * width
    triples = 0
    pairs = 0
    for p in range(width):
        # A permutation of states at each site can send any initial lamps to off.
        dist = {(off, p): 0}
        queue = deque([(off, p)])
        while queue:
            c, x = queue.popleft()
            adj = [(c, y) for y in (x - 1, x + 1) if 0 <= y < width]
            adj.extend((c[:x] + (v,) + c[x + 1 :], x) for v in range(q) if v != c[x])
            for s in adj:
                if s not in dist:
                    dist[s] = dist[c, x] + 1
                    queue.append(s)
        assert len(dist) == width * len(states)

        def radius(c, d):
            return max((abs(i - p) for i in range(width) if c[i] != d[i]), default=0)

        radii = {c: radius(off, c) for c in states}
        for (c, x), delta in dist.items():
            r = radii[c]
            assert max(abs(p - x), r) <= delta <= abs(p - x) + 6 * r + 1
            changed = [i for i in range(width) if c[i]]
            span = max([p, x] + changed) - min([p, x] + changed)
            assert delta == len(changed) + 2 * span - abs(x - p)
            pairs += 1
        for c, d in product(states, repeat=2):
            assert radius(c, d) <= max(radii[c], radii[d])
            triples += 1
    print(f"{q} states, {width} sites: {pairs} distances, {triples} radius comparisons")


def rays():
    def support(p):
        return set(range(1, p + 1)) if p > 0 else set(range(p, 0))

    for p, q in product(range(-64, 65), repeat=2):
        changed = support(p) ^ support(q)
        assert len(changed) == abs(p - q)
        assert all(min(p, q) <= i <= max(p, q) for i in changed)
        assert len(support(p)) == abs(p)
    print("Two paths checked on cursor positions from -64 to 64.")


if __name__ == "__main__":
    distance_test(2, 7)
    distance_test(3, 5)
    rays()
