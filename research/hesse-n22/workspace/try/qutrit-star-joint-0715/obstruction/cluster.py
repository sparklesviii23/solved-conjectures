"""Exact high-trace overlap concentration forced by physical binary failure."""
from fractions import Fraction as F


def verify():
    alpha = (1-F(143, 200))/3
    low_weight = F(1801, 2500)
    high_weight = 1-low_weight
    m = F(1617, 5000)
    high_trace = (1-low_weight*m)/high_weight
    epsilon = high_weight*(1-2*alpha-alpha*high_trace/m)
    assert 0 < epsilon < F(1, 3)
    total_dispersion = (2*high_weight*epsilon
                        * max(2, low_weight/(F(1, 3)-epsilon)))
    mean_overlap = 1-total_dispersion/(F(4, 5)*high_weight**2)
    assert mean_overlap == F(367003308493, 375449719338)
    assert mean_overlap > F(23, 24)
    print("Binary failure at the two-type traces requires mean distinct high-group overlap >=",
          mean_overlap, "above all overlaps of the 24-grid.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions must be enabled")
    verify()
