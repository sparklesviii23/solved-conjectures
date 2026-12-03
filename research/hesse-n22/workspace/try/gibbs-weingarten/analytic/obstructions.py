"""Exact rational arithmetic for the explicit dual and primal obstructions."""

from fractions import Fraction
from itertools import product
from math import comb, factorial, prod


def dual_obstruction(dimension, power, visibility, rare_trace):
    """Certificate conditions for the all-weight, all-gamma contact obstruction.

    The uniform argument is given in ANALYTIC.md. A true result gives a finite
    tuple with regular trace listed below and rare effect coefficient 1/L**2.
    """
    d, k, v, large = dimension, power, Fraction(visibility), Fraction(rare_trace)
    if d < 2 or k < 1 or large <= 1 or not Fraction(k, d + k) < v <= 1:
        raise ValueError("Require d >= 2, k >= 1, L > 1, and k/(d+k) < v <= 1")

    regular_trace = (d - 1 / large) / (d - 1 / large ** 2)
    minimum_regular_factor = (1 - regular_trace / large) ** k
    complement_factor = minimum_regular_factor ** (d - 1)
    rare_margin = complement_factor / (d + k) - (1 - v) / d
    small_weight_cutoff = v / (4 * d)
    dirichlet_moment = Fraction(factorial(d - 1) * factorial(k) ** d,
                               factorial(d * (k + 1) - 1))
    rare_penalty = small_weight_cutoff * large * d * rare_margin * complement_factor * dirichlet_moment
    regular_error = d * k * regular_trace / large
    certified = (regular_error <= v * (d - 1) / (4 * d)
                 and rare_margin > 0 and rare_penalty > 1)
    return certified, regular_trace


def finite_rare_trace(dimension, power, visibility):
    """Find a power-of-ten rare trace satisfying the exact inequalities."""
    rare_trace = 10
    while not dual_obstruction(dimension, power, visibility, rare_trace)[0]:
        rare_trace *= 10
    return rare_trace


def dirichlet_uniform_moment(powers):
    numerator = factorial(len(powers) - 1)
    for power in powers:
        numerator *= factorial(power)
    return Fraction(numerator, factorial(sum(powers) + len(powers) - 1))


def primal_flag_trace(power, dimension=3):
    """Haar normalizer and tr M_flag on a flag plus a weighted projective k-design."""
    d = dimension
    planar_weight = Fraction(d - 1, comb(d + power - 2, power))
    coefficients = [planar_weight * comb(power, degree) * (-1) ** degree
                    for degree in range(power + 1)]
    coefficients[power] += 1
    degrees = range(power + 1)
    normalizer = sum(prod(coefficients[a] for a in powers) * dirichlet_uniform_moment(powers)
                     for powers in product(degrees, repeat=d))
    flagged = d * sum(prod(coefficients[a] for a in powers) * dirichlet_uniform_moment((power, *powers))
                      for powers in product(degrees, repeat=d - 1))
    return normalizer, flagged / normalizer


def uniform_gibbs_transfer_temperature(dimension, visibility, contact_floor):
    """A rational sufficient beta given an established contact floor."""
    d, v, floor = dimension, Fraction(visibility), Fraction(contact_floor)
    if d < 2 or not 0 <= v < floor <= 1:
        raise ValueError("Require d >= 2 and 0 <= v < contact_floor <= 1")
    t = (1 - v) / d
    tau = d * t / (2 * (d - 1))
    margin = min(t / 4, (floor - v) / d)
    radius = margin / 4
    covering_base = 1 + 2 * d / radius
    m = (2 * d - 1).bit_length()
    n = 0
    while (1 << n) < covering_base:
        n += 1
    return 2 * (d * m + 2 * d * d * n) / (margin * tau)


def primal_rare_qutrit_finite_upper(power, epsilon, limiting_cost):
    """Upper visibility bound on the finite rare qutrit primal contact tuple."""
    e = Fraction(epsilon)
    floor = Fraction(1, 3 ** (power - 1))
    if not 0 < e < floor:
        raise ValueError("Require 0 < epsilon < 3**(1-power)")
    column_moment = Fraction(2, (power + 1) * (power + 2))
    weighted_rare_mass = 3 * (3 - (3 - e) * e) * (floor - e) ** 2 * column_moment
    rare_share = weighted_rare_mass / (weighted_rare_mass + 3 * e)
    relative_tilt = ((floor - e) / (floor + e)) ** 2
    return 1 - 3 * rare_share * relative_tilt * limiting_cost
