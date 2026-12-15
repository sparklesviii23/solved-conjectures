"""Rational checks for the hexagon, active form gaps, and separation."""

from fractions import Fraction as F


def forms(s, t):
    return s, -s, t, -t, F(2, 3) * (s - t), F(2, 3) * (t - s)


vertices = [(1, 1), (1, -F(1, 2)), (F(1, 2), -1)]
vertices += [(-s, -t) for s, t in vertices]
d = F(3, 2)
assert all(max(forms(*v)) == 1 for v in vertices)
assert [
    max(forms(s - x, t - y))
    for (s, t), (x, y) in zip(vertices, vertices[1:] + vertices[:1])
] == [d, F(1, 2), d] * 2
count = 0
for k in range(13, 25):
    h = F(1, 2**k)
    A, B = 1 + 8 * h, 1 - 8 * h
    u, v = 1 - h, -F(1, 2) + h
    assert A * u - B * v == d + 2 * h
    for t in (u, v):
        assert max(forms(1, t)[1:]) <= 1 - 2 * h / 3
    for p in range(2, 33):
        power = A**p + B**p
        assert (4 * B) ** p > power
        assert 2 * (d + 2 * h) ** p > power * d**p
        count += 1
print("Six side lengths pass.")
print("Strict separation and active form gaps checked:", count)
