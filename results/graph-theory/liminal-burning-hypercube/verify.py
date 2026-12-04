"""Exact finite replay of the Saboteur construction (Python 3.10+)."""
from itertools import product


def rainbow(coords):
    w = len(coords)
    assert w >= 3
    if w == 3:
        return {2: sum(coords[:2])}
    if w == 4:
        return {2: sum(coords[:2]), 3: coords[0] | coords[2] | coords[3]}
    u, v = coords[-2:]
    return {2: u | v, **{s + 1: a | v for s, a in rainbow(coords[:-2]).items()},
            w - 1: sum(coords) ^ v}


def small_block(coords, k, h):
    if h == 0:
        return {}
    families = {1: coords[:k]}
    assert len(families[1]) == k
    if h > 1:
        assert len(coords) >= 2 * k + 2 * h - 3
        tags = coords[k:2*k]
        guards = coords[2*k:2*k + h - 1]
        fillers = coords[2*k + h - 1:]
        for s in range(2, h + 1):
            families[s] = [t | guards[s - 2] | sum(fillers[:s - 2]) for t in tags]
    return families


def menus(n, k):
    m = (k - 1).bit_length()
    coords = [1 << i for i in range(n)]
    full = sum(coords)
    e, f = coords[-2:]
    initial = [0] + coords[:k - 1]
    result = {s + 1: [a | e for a in fam] for s, fam in
              small_block([i for i in coords if i != e], k, m + 1).items()}
    tags = [sum(t) for t in product(*zip(coords[:2*m:2], coords[1:2*m:2]))][:k]
    for s, a in rainbow(coords[2*m:-2]).items():
        result[s + m + 1] = [a | t | f for t in tags]
    for s, fam in small_block(coords[:-2], k, m - 1).items():
        result[n - s - 2] = [full ^ (a | e | f) for a in fam]
    ending = [full] + [full ^ t for t in coords]
    return initial, result, ending


def check_game(n, k, initial, mid, terminal):
    assert set(mid) == set(range(2, n - 2))
    assert len(initial) == len(set(initial)) == k
    assert len(terminal) == len(set(terminal)) >= k >= 2
    for i, row in mid.items():
        assert len(row) == len(set(row)) == k
        assert all(a.bit_count() == i for a in row)
        for a in row:
            assert all((a ^ b).bit_count() > n - 2 - i for b in terminal)
            for j in range(i + 1, n - 2):
                assert all((a ^ b).bit_count() > j - i for b in mid[j])
    possible_reveals = [a for row in mid.values() for a in row] + terminal
    assert len(possible_reveals) == len(set(possible_reveals))
    assert all(v.bit_count() > n - 3 for v in terminal)
    all_reveals = set(possible_reveals)
    for first in initial:
        assert not all_reveals.intersection(v ^ first for v in initial)


def main():
    instances = 0
    for k in range(2, 25):
        m = (k - 1).bit_length()
        threshold = max(7, 2 * k + 2 * m)
        for n in (threshold, threshold + 1, threshold + 3):
            check_game(n, k, *menus(n, k))
            instances += 1
    n, k = 10, 3
    initial, mid, terminal = menus(n, k)
    mid[3][0] = mid[2][0] | next(1 << i for i in range(n) if not mid[2][0] & (1 << i))
    try:
        check_game(n, k, initial, mid, terminal)
    except AssertionError:
        pass
    else:
        raise AssertionError("nested-menu control was not detected")
    print(f"PASS: {instances} constructions, k=2..24, three dimensions per k, and nested-menu control")


if __name__ == "__main__":
    main()
