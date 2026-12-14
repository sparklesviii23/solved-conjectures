"""Exact checks of identities used in the proof. No optimality search."""
from fractions import Fraction as Q
from math import factorial as fac


def coefficients(q):
    c = Q(8, q)
    a = Q(2, fac(q))
    eta = a*c*c*q*(q-1)/4*(2/c)**q
    b = a*(c/2)**q*q*(q-1)/(2*q*(2*q-1))
    assert 4*eta < 1 and c < 1
    # Surviving frequencies through degree 2q, excluding the constant.
    modes = [j for j in range(1, 2*q+1)
             if any((j-k) % (q*q) == 0 for k in (0, q, -q, 2*q, -2*q))]
    assert modes == [q, 2*q]
    for j, target in zip(modes, (a, b)):
        assert 4*eta*(c/2)**j/(c*c*j*(j-1)) == target
    # Divide the radial and tangential series to relative degree two.
    # L/(a y^q)=1+l y^2, K0'=y-y^3/2, K0''=1/2-3y^2/4.
    l = Q(1, q+1) - 1
    radial = Q(3, 2) + 2*l*(q+2)/q
    tangent = Q(1, 2) + 2*l
    assert radial-tangent == 1-Q(4, q+1)
    coeff = (radial-tangent)*q*q*a*a/4 + a*a/2 - Q(4, fac(2*q))
    assert 0 < coeff < q*q*a*a
    return b/(q*q*a*a)


def dependence(q):
    # Check the alternating relation on a basis of reflection-invariant vectors.
    for j in range(q):
        assert (-1)**j + (-1)**((1-j) % q) == 0
    values = [1 + min(j, (1-j) % q) for j in range(q)]
    assert len({tuple(values[k:]+values[:k]) for k in range(q)}) == q
    for h in (0, 1):
        weights = [2 + h*(-1)**k for k in range(q)]
        assert sum(weights) == 2*q and min(weights) > 0
        for j in range(q):
            assert sum(weights[k]*values[(j-k) % q] for k in range(q)) == 2*sum(values)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    ratios = []
    for q in range(10, 130, 2):
        ratios.append(coefficients(q))
        dependence(q)
    print("60 even sizes from 10 to 128. Channel weights and Taylor coefficients checked.")
    print("Reflection and two distinct mixing laws checked with exact integers.")
    print("Floor of b/(q^2 a^2) at q=128:", int(ratios[-1]))
    print("These identities alone do not certify optimality at any tested size.")
