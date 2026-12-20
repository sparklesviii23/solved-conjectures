# (c) 2026 Vlad-Andrei Pomirleanu
"""Zero extension of reduction dimensions for binary32 kernel reproducibility."""


def width(n):
    return max(32, 1 << (n - 1).bit_length()) if n <= 512 else n


def tile(o, x, fill=0):
    extra = width(len(x)) - len(x)
    if not extra:
        return x
    return o.cat((x, o.zeros((extra, *x.shape[1:]), x.dtype) + fill), 0)


def sumall(o, x):
    return tile(o, x).sum()


def mul(o, x, w):
    return (tile(o, x) @ w)[: len(x)]
