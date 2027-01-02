"""Finite checks for the block image and multiplicity formulas."""
from check_exact import D


def counts(c, b):
    M = 1 << b
    a = [0]*M
    for x in range(M):
        a[(D(x)-c*x) % M] += 1
    return a


def verify(b):
    M = 1 << b
    second, thick = 0, 0
    for c in range(M):
        a = counts(c, b)
        assert max(a) <= 1 << ((b+1)//2)
        second += sum(v*v for v in a)
        large = sum(v for v in a if 2*v >= b)
        thick += large
        if b <= 7:
            for t in (b, b+1, b+4):
                p = sum(bool(v) for v in counts(c, t))
                prev = sum(bool(v) for v in counts(c-b, t-b))
                assert p*b <= (M-large)*prev*b + (2*large << (t-b))
    assert 2*second == (2+b)*M*M
    assert thick >= M*(1 << (b//2))


def shifted(m):
    M = 1 << m
    a = (m+1)//2
    for q in range(1, M, 2):
        y, x = divmod(q, 1 << a)
        inv = pow(x, -1, M)
        h = D(x)*inv % M
        assert (h + (inv*(D(y)-(h-a)*y) << a) - D(q)*pow(q, -1, M)) % M == 0


if __name__ == "__main__":
    for b in range(3, 10, 2):
        verify(b)
    for m in range(2, 17):
        shifted(m)
    print("PASS block collision counts, image bounds, shifted odd quotients")
