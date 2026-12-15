"""Check the real Hessian and stationarity test on a grid of phase offsets."""

from math import cos, sin, pi, isclose

count = 0
for k in range(3):
    for i in range(-20, 21):
        for j in range(-20, 21):
            x, y = i / 1000, j / 1000
            d = x - y
            diff = k * pi / 2 - d
            v = 1 + 2j * x
            w = (1j**k) * (1 + 2j * y)
            test = cos(diff) * abs(v - w) ** 2 - 2 * d * sin(diff)
            if k == 0:
                value = 4 * d * d * cos(d) + 2 * d * sin(d)
                assert test <= 6 * d * d + 1e-14
            elif k == 1:
                value = (2 - 4 * d + 4 * (x * x + y * y)) * sin(d) - 2 * d * cos(d)
                assert test <= -4 * d * d + 32 * 0.01 * (x * x + y * y) + 1e-14
            else:
                value = -4 * (1 + (x + y) ** 2) * cos(d) - 2 * d * sin(d)
                assert test <= -3
            assert isclose(test, value, abs_tol=1e-13)
            count += 1
print("Corrected edge contributions checked:", count)
for i in range(1, 101):
    t = -i / 1000
    assert 3 * sin(t) - sin(3 * t) < 0
    assert isclose(3 * sin(t) - sin(3 * t), 4 * sin(t) ** 3, abs_tol=1e-14)
print("Exact four-group descent checked numerically at 100 negative increments.")
