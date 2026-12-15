"""Exact checks of the slope comparison and the elimination step."""

from itertools import product

intervals = [(u, v) for u in range(13) for v in range(u, 13)]
slopes = 0
for (l, h), (L, H) in product(intervals, repeat=2):
    if l > L or h > H:
        continue
    for m in range(10):
        assert (H**m - L**m) * (h - l) >= (h**m - l**m) * (H - L)
        slopes += 1

count = 0
for a in range(11):
    for b in range(11 - a):
        c = 10 - a - b
        for x, y, z, w in product(range(11), repeat=4):
            t11, t12, t21, t22 = (
                b * x + c * y,
                b * z + c * w,
                a * x + b * y,
                a * z + b * w,
            )
            r = y * t11 - x * t12
            s = w * t21 - z * t22
            t = y * t21 - z * t12
            assert r == c * (y * y - x * w) - b * x * (z - y)
            assert s == a * (x * w - z * z) - b * w * (z - y)
            count += 1
            if (
                (t11 == 0 and x)
                or (t12 == 0 and y)
                or (t21 == 0 and z)
                or (t22 == 0 and w)
            ):
                continue
            if min(r, s, t) >= 0:
                assert y >= z
print(slopes, "ordered interval checks for monomials of degrees 0 to 9.")
print(count, "grid cases with all 66 edge laws in tenths, including the boundary.")
