"""Exact scalar part of the sixfold trace gap proof. No external dependencies."""

from fractions import Fraction as F


def verify(v=F(601, 800), ratio=6):
    if not __debug__:
        raise RuntimeError("Enable assertions")
    a = (1 - v) / 3
    q = F(81649, 100000)
    beta = (1 - q) / 2
    g = 1 - (2 + ratio) * a
    b0 = F(159, 200)
    assert 0 < q < 1 and 3 * q * q < 2
    assert 0 < g < 1 and a < beta and beta < (q + beta) * (1 - g) ** 2
    f = g * (q - beta * g / (1 - g))
    assert f > 0
    C = ratio * a + 2 * (a - beta) - f
    lam, k = F(47, 100), F(93, 1000)
    d = f - (1 - lam) * (q + beta) * g
    assert 0 < lam < 1 and k > 0 and d > 0
    # Maximize W-kx <= -d/2 + h^T u - u^T M u/2.
    A, B, D = 3 * d, -lam * (q + beta), 4 * q
    H, J = d - k, q - beta
    det = A * D - B * B
    assert det > 0 and A > 0
    upper = ((D * H * H - 2 * B * H * J + A * J * J) / det - d) / 2
    small = C - k - 3 * b0 * max(upper, 0)
    assert small > F(1, 500), small
    # Concave tangent of (1-1/sqrt(1+t))/2 at t = 1/u^2 - 1.
    u = F(769, 1000)
    slope = u**3 / 4
    intercept = (1 - u) / 2 - slope * (1 / u**2 - 1)
    r = F(2449, 1000)
    assert 0 < u < 1 and 1 < r and r * r < ratio
    p = 2 * a - slope - intercept
    assert p > 0
    large = p * (1 + (ratio - 1) * b0) + slope * (1 + (r - 1) * b0) ** 2 / 3 - v / 3
    assert large > F(1, 2000), large
    return small, large


if __name__ == "__main__":
    lo, hi = verify()
    print("v = 601/800, adjacent trace ratio >= 6")
    print("b <= 159/200: score / max low trace >=", lo, "> 1/500")
    print("b >= 159/200: score / min trace >=", hi, "> 1/2000")
    for args in [(F(76, 100), 6), (F(601, 800), 5)]:
        try:
            verify(*args)
        except AssertionError:
            print("Rejected out-of-range substitution", args)
        else:
            raise RuntimeError("unexpected pass")
