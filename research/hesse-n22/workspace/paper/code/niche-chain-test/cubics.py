#!/usr/bin/env python3
"""Fast Hesse diagnostic for Gram interlacing and finite free convolution.

For iid unit-ray projectors with mean I/3, independence gives expected
Gram coefficients e1=3, e2=3(1-1/3), e3=6/27. The last identity follows
by expanding the squared determinant of the three independent ray
columns and contracting each covariance I/3. Equivalently, each iid
slot acts on the running characteristic polynomial by 1-D/3, where
D is differentiation. For each iid prefix, the next rank-one updates
of the fixed prefix sum interlace that sum. Any convex combination of
their cubics is real-rooted, and applying (1-D/3) for the remaining
slots preserves real-rootedness by interlacing of a polynomial and its
derivative. Thus the iid prefix family interlaces. The iid polynomial
is also the finite free additive cube of x²(x-1).

The 84 unordered distinct Hesse Gram matrices have e1=3 and e2=9/4.
Use the cyclic shifts of (0,1,-omega**k)/sqrt(2) as the nine rays.
Three triples have the same zero coordinate and determinant zero.
Among the 27 triples with one ray from each zero-coordinate class,
the determinant before normalizing is 1-omega**(i+j+k), giving nine
zeros. The 54 remaining triples contain two rays with the same zero
coordinate, giving an unnormalized determinant of magnitude sqrt(3).
Hence the 72 nonzero squared determinants are all 3/8.
The two distinct-triple cubics share interlacer roots 1/2 and 3/2.
The finite free additive cube of a trace-one cost with spectrum
(0, epsilon, 1-epsilon) has e2=2+3d and e3=2/9+2d, where d=epsilon(1-epsilon).
Indeed averaging independent unitary conjugates makes the determinant
contribution with two slots from one matrix and one from a different
matrix equal to d/3, and the contribution from three matrices 2/9.

An independent Hesse triple can be rephased to have circulant Gram
matrix: all off-diagonal magnitudes agree and the three oriented
off-diagonal entries can be given the same phase. Its rays therefore
have coordinates a_k=sqrt(lambda_k/3) for the first ray in a physical
Fourier eigenbasis; the other rays follow by an order-three unitary.
With v the least eigenvector, put w_j=(I-P_j)v/||(I-P_j)v||. Choose
A_j=epsilon(I-P_j)+(1-2epsilon)w_j w_j*, trace one. The first w_j has
coordinates b=(sqrt(1-s),-sqrt(s/(1-s))*a_1,-sqrt(s/(1-s))*a_2),
where s=lambda_0/3. Choose the other six costs with the same individual
spectrum (0, epsilon, 1-epsilon) and corresponding Hesse kernels.

Three unused labels can explicitly pass on the same tuple. Assign each
one a different coordinate basis vector e_j. Choose its expensive
direction w perpendicular to both its contact ray and e_j; the
orthogonal complement of their span has dimension at least one. Each
assigned e_j then costs at most epsilon. This gives another triple
of physical visibility at least 1-3*epsilon = 997/1000, while every
individual spectrum and every Gram cubic stay as above.

Twirl any feasible three-slot POVM by the cyclic unitary and slot
permutation. Its first effect has diagonal 1/3, so it is the Gram of
three unit vectors y_k divided by 3. The sum of the three assigned
costs is epsilon*(3-||sum a_k y_k||^2)
+(1-2epsilon)*||sum b_k y_k||^2. Triangle and reverse triangle give
simultaneous minima for y_0=y_1=y_2 because a_k>0, b_1,b_2<0, and
b_0>|b_1|+|b_2|. This computes the exact SDP optimum, and the Three-median
identity gives visibility one minus that cost. The three effects
attain the optimum and are orthogonal rank-one projectors.
For the strict comparison with 3/4, the smallest independent Gram root
lies in (23/100, 6/25), with the other roots in (1/2,1) and (1,2).
Thus s<2/25, b_0>19/20, and |b_1|+|b_2|<=sqrt(2s)<2/5.
The assigned cost is at least (1-2*epsilon)*(11/20)^2, greater than 1/4.

A selector using any Gram cubics and the additive or multiplicative
finite free convolutions of individual cost characteristic polynomials
cannot see these cost orientations. Choose the above costs after
fixing its output. If the output is dependent or repeated, use a common
orthogonal v instead, giving assigned cost at least 1-epsilon. The
failure concerns this selector, with all data from a physical tuple.

One global iid averaged cost polynomial also leaves the placement of
the cost template unidentifiable among independent triples. Express
the Hesse labels as the Weyl orbit indexed by F_3^2. Weyl translations
and the unitaries given by Fourier transform and diag(1,omega,omega)
induce translations, a quarter-turn, and a shear of the label plane.
The latter two fix the fiducial ray and generate SL(2,3). This affine
group permutes the 12 dependent triples as the affine lines and is
transitive on the 72 unordered triangles. Transport the template to an
arbitrary independent output triple. The transport permutes the costs
and conjugates all of them by the same unitary, preserving the global
iid polynomial under the uniform Parseval weights.
"""

from fractions import Fraction
from math import acos, cos, pi, sqrt


def gram_cubic(second, determinant):
    return (1, -3, second, -determinant)


def roots(cubic):
    _, _, second, constant = cubic
    linear = second - 3
    offset = second + constant - 2
    radius = sqrt(-linear / 3)
    phase = acos(max(-1.0, min(1.0, -offset / (2 * radius**3)))) / 3
    return sorted(1 + 2 * radius * cos(phase + 2 * pi * k / 3) for k in range(3))


def main():
    epsilon = Fraction(1, 1000)
    cost_second = epsilon * (1 - epsilon)
    iid = gram_cubic(2, Fraction(2, 9))
    distinct = gram_cubic(Fraction(9, 4), Fraction(72, 84) * Fraction(3, 8))
    independent = gram_cubic(Fraction(9, 4), Fraction(3, 8))
    finite_free = gram_cubic(2 + 3 * cost_second, Fraction(2, 9) + 2 * cost_second)
    for name, cubic in (
        ("iid", iid),
        ("distinct", distinct),
        ("independent", independent),
        ("finite free anisotropic cost", finite_free),
    ):
        print(f"{name} cubic {cubic}; roots {roots(cubic)}")

    _, _, second, constant = independent
    for left, right in ((Fraction(23, 100), Fraction(6, 25)), (Fraction(1, 2), 1), (1, 2)):
        left_value = left**3 - 3 * left**2 + second * left + constant
        right_value = right**3 - 3 * right**2 + second * right + constant
        assert left_value * right_value < 0
    assert (1 - 2 * epsilon) * Fraction(11, 20)**2 > Fraction(1, 4)

    a = [sqrt(root / 3) for root in roots(independent)]
    s = a[0] ** 2
    gap = sqrt(1 - s) - sqrt(s / (1 - s)) * (a[1] + a[2])
    assert gap > 0
    selected_cost = epsilon * (3 - sum(a)**2) + (1 - 2 * epsilon) * gap**2
    isotropic_visibility = (sum(a)**2 - 1) / 2
    assert abs(isotropic_visibility - (1 + 4 * cos(pi / 9)) / 6) < 1e-14
    assert 1 - selected_cost < 3 / 4
    print(f"isotropic independent-triple visibility {isotropic_visibility:.15f}")
    print(f"anisotropic selected-triple exact visibility {1 - selected_cost:.15f}")


if __name__ == "__main__":
    main()
