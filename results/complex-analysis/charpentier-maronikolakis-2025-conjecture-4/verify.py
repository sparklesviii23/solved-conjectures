"""Exact examples of the choice of gap and the count of excluded indices."""

from fractions import Fraction


def example(r, rho, R, d):
    q = Fraction(r, rho)
    H = Fraction(R + rho, R - rho)
    # Choose j so that H/j=1/s and theta=1/d, with d dividing s.
    s = d
    while (H * s).denominator != 1 or (2 * R) * q ** (s // d) >= 1:
        s += d
    j = int(H * s)
    assert j >= 2 and H / j == Fraction(1, s)
    # For illustration take C=2. Raise the full estimate to the s-th power.
    n = s
    while True:
        m = (n + d - 1) // d
        tail = 2 * (2 * R) ** n * (4 * q ** (m + 1) / (1 - q)) ** s
        if tail < 1:
            break
        n *= 2
    assert (2 * R) ** d * q**s < 1
    assert m == len([k for k in range(n + 1) if d * k < n])
    assert Fraction(m, n + 1) <= Fraction(1, d)
    return j, n


if __name__ == "__main__":
    for r, rho, R in [(1, 2, 3), (2, 4, 6), (3, 4, 5)]:
        pairs = [example(r, rho, R, d) for d in (2, 3, 5, 10)]
        print(
            f"Radii {r}, {rho}, {R}. Pairs (j,n) for theta = 1/2, 1/3, 1/5, 1/10: {pairs}"
        )
    print(
        "All 12 rational tail and counting examples passed. The analytic proof is separate."
    )
