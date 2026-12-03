"""Rational constants for the phased-SIC moving-clock inclusion in Tube.md."""
from fractions import Fraction as Q


def verify():
    # The angle alpha=pi/9 has cos(alpha) the unique root >1/2.
    lower, upper = Q(939, 1000), Q(94, 100)
    cubic = lambda c: 8*c**3 - 6*c - 1
    assert cubic(lower) < 0 < cubic(upper)
    h0, v, d = Q(79, 100), Q(3, 4), Q(1, 12000)
    assert (1 + 4*lower)/6 > h0
    # Gram minimum for the 54 two-row and 18 selected three-row triples.
    s = Q(1, 20)
    assert Q(3, 8) / Q(9, 4) > s and 1 - upper > s
    polar_rate = 6/(2*s - 3*d)
    assert polar_rate < 61
    assert (Q(17, 10) + 61*d)**2 < 3
    projector_rate = 36
    assert Q(61) / Q(17, 10) < projector_rate

    inverse_error = 12 * projector_rate * d / h0
    assert inverse_error < 1
    max_change = 4 * (1 + projector_rate) * d / (3*h0*(1-inverse_error))
    reserve = (1 - v/h0)/9
    assert max_change < reserve
    print("Phased-SIC moving-clock tube at v=3/4: max projector distance 1/12000.")
    print(f"Postprocessing correction at most {max_change}, reserve at least {reserve}.")


if __name__ == "__main__":
    verify()
