"""Small free product balls and square detours."""

from collections import deque


def step(w, g):
    # A syllable is either a nonzero c exponent or a nonzero grid pair.
    if isinstance(g, int):
        if not w or type(w[-1]) != int:
            return w + (g,)
        v = w[-1] + g
        return w[:-1] + ((v,) if v else ())
    if not w or type(w[-1]) == int:
        return w + (g,)
    v = tuple(i + j for i, j in zip(w[-1], g))
    return w[:-1] + ((v,) if any(v) else ())


def check_ball(radius):
    generators = [1, -1, (1, 0), (-1, 0), (0, 1), (0, -1)]
    dist = {(): 0}
    queue = deque([()])
    tested = 0

    def side(w):
        return 0 if type(w[0]) != int else (1 if w[0] > 0 else -1)

    while queue:
        w = queue.popleft()
        if dist[w] == radius:
            continue
        for g in generators:
            u = step(w, g)
            if u and w:
                assert side(w) == side(u)
                tested += 1
            if u not in dist:
                dist[u] = dist[w] + 1
                queue.append(u)
    for k in range(1, radius + 1):
        assert dist[(k,)] == dist[(-k,)] == k
    print(
        f"Radius {radius}: {len(dist)} vertices and {tested} directed steps away from the deleted identity."
    )


def detours():
    total = 0
    for d in range(1, 65):
        n = d + 1
        up = {(x, n) for x in range(-n, n + 1)}
        up.update((x, y) for x in (-n, n) for y in range(n + 1))
        down = {(x, -y) for x, y in up}
        # Above or below this range the entire rectangle is farther than d.
        for j in range(-n - d, n + d + 1):
            distances = [
                min(abs(x) + abs(y - j) for x, y in path) for path in (up, down)
            ]
            assert max(distances) > d
            total += 1
    print(f"{total} candidate crossings checked for D from 1 through 64.")


if __name__ == "__main__":
    check_ball(7)
    detours()
