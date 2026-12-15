"""Generate the vertex set and check the whole induced graph and distances."""

from collections import deque


def label(x, d):
    # B-edge incident to x. Bits are numbered starting with 1.
    z = x & ((1 << (d - 1)) - 1)
    if not z:
        return 9
    i = (z & -z).bit_length() + 1
    w = (x >> i).bit_count()
    if i == 2:
        return (2, 8)[w % 2]
    return ((4, 11, 15), (5, 6, 9))[i % 2][w % 3]


def channel(x, d):
    a = (x >> 1).bit_count() % 2
    b = label(x, d)
    if a == 0:
        if b == 2 and label(x ^ 1, d) == 4:
            return [1, 3, 2]
        return {
            2: [1, 0, 2],
            8: [1, 0, 8],
            4: [1, 0, 4],
            11: [1, 3, 11],
            15: [1, 3, 7, 15],
            5: [1, 5],
            6: [1, 3, 7, 6],
            9: [1, 9],
        }[b]
    if b == 8 and label(x ^ 1, d) == 11:
        return [14, 12, 8]
    return {
        2: [14, 10, 2],
        8: [14, 10, 8],
        4: [14, 12, 4],
        11: [14, 10, 11],
        15: [14, 15],
        5: [14, 12, 13, 5],
        6: [14, 6],
        9: [14, 12, 13, 9],
    }[b]


def vertices(n):
    if n <= 3:
        return set(range(4))
    if n <= 5:
        return {0, 1, 3, 7, 15, 14, 12, 8}
    d = n - 4
    return {(x << 4) + u for x in range(1 << d) for u in channel(x, d)}


def neighbors(x, n):
    for i in range(n):
        yield x ^ (1 << i)


def check(n, S):
    assert all(0 <= x < 1 << n for x in S)
    assert all(sum(y in S for y in neighbors(x, n)) == 2 for x in S)
    # Traverse only the proposed cycle.
    start = next(iter(S))
    seen = {start}
    q = deque([start])
    while q:
        for y in neighbors(q.popleft(), n):
            if y in S and y not in seen:
                seen.add(y)
                q.append(y)
    assert seen == S
    # Distances in the ambient cube, with all cycle vertices as sources.
    dist = {x: 0 for x in S}
    q = deque(S)
    while q:
        x = q.popleft()
        for y in neighbors(x, n):
            if y not in dist:
                dist[y] = dist[x] + 1
                q.append(y)
    assert len(dist) == 1 << n
    assert max(dist.values()) <= 2
    return len(S), max(dist.values())


if __name__ == "__main__":
    print("dimension, cycle length, covering radius")
    for n in range(2, 17):
        print(n, *check(n, vertices(n)))
    try:
        check(3, set(range(8)))
    except AssertionError:
        print("Chorded Gray cycle rejected")
    else:
        raise AssertionError("Failed negative control")
