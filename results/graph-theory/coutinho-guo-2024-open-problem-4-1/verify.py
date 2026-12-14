"""Exact checks for the two-layer construction. Coordinates here start at zero."""
from random import Random

A0 = {5, 7, 10, 13, 14}
B0 = {2, 4, 5, 6, 7, 8, 9, 10, 14, 15}
C0 = {0, 1, 4, 7, 9, 11, 15}


def parity(x):
    return bin(x).count("1") % 2


def character(s, x):
    return 1-2*parity(s & x)


def sign(pairs, x):
    return (-1)**sum((x >> j) & (x >> k) & 1 for j, k in pairs)


def indicator_sum(s, coords):
    return sum(character(s, x) for x in coords)


def walsh(pairs, s, dim, offset=0):
    """Walsh sum of the matching sign on offset + the initial dim coordinates."""
    assert not (offset & ((1 << dim)-1))
    value = character(s, offset)*sign(pairs, offset)
    for j, k in pairs:
        if k < dim:
            value *= 2*(-1)**((s >> j) & (s >> k) & 1)
        elif j < dim:
            if ((s >> j) ^ (offset >> k)) & 1:
                return 0
            value *= 2
    return value


def stages(r):
    pos = 4
    for i in range(2, 15*r):
        assert pos >= 2*i
        yield i, pos, pos+1, pos+2 if i <= 2*r+1 else None
        pos += 3 if i <= 2*r+1 else 2
    assert pos == 32*r


def matchings(r):
    n = 32*r
    f = [(0, 2)] + [(j, j+3) for j in range(1, n-3, 2)] + [(n-3, n-1)]
    g = [(j, j+1) for j in range(0, n, 2)]
    assert sorted(j for pair in f for j in pair) == list(range(n))
    return f, g


def adjacent(r, u, v):
    """Adjacency oracle for vertices (layer, vector), layers 0 and 1."""
    l, x = u
    k, y = v
    assert r >= 4 and 0 <= x < (1 << (32*r)) and 0 <= y < (1 << (32*r))
    assert l in (0, 1) and k in (0, 1)
    w = x ^ y
    if w < 16:
        return w in (C0 if l != k else (A0 if l == 0 else B0))
    f, g = matchings(r)
    top = w.bit_length()-1
    for i, t, d, z in stages(r):
        if (w ^ (1 << top)) >= (1 << (2*i)):
            continue
        if l != k and top == z:
            return sign(g, w) == -1
        if l == k and top == t:
            return sign(g, w) == 1
        if l == k and top == d:
            return sign(g, w) == 1-2*l
    if l != k:
        return w < (1 << (6*r+4)) and sign(g, w) == 1
    return sign(f, w) == 1-2*l


def triple(r, s):
    n = 32*r
    h = 6*r+4
    f, g = matchings(r)
    a, b, c = [indicator_sum(s, H) for H in (A0, B0, C0)]
    trace = (1 << n)*(s == 0) + a+b-16*(s & 15 == 0)
    diff = walsh(f, s, n)+a-b-walsh(f, s, 4)
    cross = ((1 << h)*(s % (1 << h) == 0)+walsh(g, s, h))//2
    cross += c-(16*(s & 15 == 0)+walsh(g, s, 4))//2
    for i, t, d, z in stages(r):
        trace += walsh(g, s, 2*i, 1 << t)
        diff += walsh(g, s, 2*i, 1 << d)
        for q in (t, d):
            term = walsh(f, s, 2*i, 1 << q)
            assert abs(term) in (0, 1 << (i+1))
            diff -= term
        if z is not None:
            assert z < h
            cross -= walsh(g, s, 2*i, 1 << z)
    assert cross % 2 == diff % 2 == 1
    assert 4*cross**2 < 2*abs(diff)
    return trace, diff, cross


def canon(x):
    return min(x % 8, (-x) % 8)


def key(S, D, C):
    return (S-4) % 8, canon(D-4), canon(C-4)


def checks():
    rng = Random(3097)
    f, g = matchings(4)
    rows = []
    for s in range(16):
        a, b, c = [indicator_sum(s, H) for H in (A0, B0, C0)]
        j = sum(character(s, x) for x in range(16) if sign(g, x) == 1)
        row = ((a+b) % 8, canon(a-b), canon(c-j))
        rows.append(row)
        S, D, C = triple(4, s)
        assert row == key(S, abs(D), abs(C))
    assert len(set(rows)) == 16
    assert ["".join(str(row[i]) for row in rows) for i in range(3)] == [
        "7153351775133157", "3311113313133131", "3313131111131333"]
    print("All 16 initial signatures agree with the table and are distinct.")
    for i, t, d, z in list(stages(4))[:4]:
        for q in (t, d, z):
            for pairs in (f, g):
                s = rng.getrandbits(128)
                direct = sum(character(s, x | (1 << q))*sign(pairs, x | (1 << q))
                             for x in range(1 << (2*i)))
                assert direct == walsh(pairs, s, 2*i, 1 << q)
    print("Direct summation agrees on 24 small translated subspaces.")
    for i, t, d, z in stages(4):
        for bit in (t, d, z):
            if bit is None:
                continue
            x = rng.getrandbits(128)
            y = x ^ (1 << bit) ^ rng.getrandbits(2*i)
            assert not adjacent(4, (0, x), (0, x))
            assert adjacent(4, (0, x), (1, x))
            for l in (0, 1):
                for k in (0, 1):
                    assert adjacent(4, (l, x), (k, y)) == adjacent(4, (k, y), (l, x))
    print("Adjacency symmetry and loop checks on all 124 stage indices at r = 4.")
    checked = 0
    for r in (4, 5):
        for s in (0, rng.getrandbits(32*r)):
            original = triple(r, s)
            for i, t, d, z in stages(r):
                for j, bit in enumerate((t, d, z)):
                    if bit is None:
                        continue
                    altered = triple(r, s ^ (1 << bit))
                    mod = 1 << (i+2)
                    assert (altered[j]-original[j]) % mod == mod//2
                    checked += 1
    print("Single-bit residue checks on full-size frequencies:", checked)


if __name__ == "__main__":
    checks()
