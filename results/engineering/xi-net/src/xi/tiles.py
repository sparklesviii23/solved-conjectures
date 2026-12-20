# (c) 2026 Vlad-Andrei Pomirleanu
"""Pad reduction operands and discard the tile fringe immediately."""


def width(n):
    return max(32, 1 << (n - 1).bit_length()) if n <= 512 else n


def tile(o, x, axis=0, size=None):
    n = x.shape[axis]
    m = size or width(n)
    if n == m:
        return x
    shape = list(x.shape)
    shape[axis] = m - n
    return o.cat((x, o.zeros(tuple(shape), x.dtype)), axis)


def square(o, x):
    return tile(o, tile(o, x), 1)


def cut(x, n):
    if n == len(x):
        return x
    return x[:n, :n]


def reduce(o, x):
    return tile(o, x).sum(0)


def allsum(o, x):
    if len(x) == width(len(x)):
        return x.sum()
    return (square(o, x) if x.ndim > 1 and x.shape[1] == len(x) else tile(o, x)).sum()


def scalar_rows(o, x):
    if x.shape[1] == len(x) and len(x) <= 64:
        return tile(o, x, 1).sum(1)
    return x.sum(1)
