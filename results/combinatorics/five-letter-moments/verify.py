#!/usr/bin/env python3
"""Exact finite replays of the row and diagonal calculations in proof.md."""
from fractions import Fraction
from math import factorial
from sys import argv


def table(n):
    rows = [[1]]
    for i in range(1, n + 1):
        row = []
        prev = rows[-1]
        for k in range(i + 1):
            row.append((row[k - 1] if k else 0)
                       + ((2*i+k+1)*prev[k] if k < i else 0))
        rows.append(row)
    return rows


def semigroup_coefficients(n):
    """The coefficient of w^m in psi_h(x) is c[m,h]*x^(2+3m/2)."""
    coeff = [Fraction(1, 2)]
    diag = [coeff[0]]
    for m in range(1, 2*n+1):
        coeff = [
            2*((coeff[h-1] if h else 0) +
               (coeff[h+1] if h+1 < len(coeff) else 0))
            / (4+3*m+h)
            if (m-h) % 2 == 0 else Fraction(0)
            for h in range(m+1)
        ]
        if m % 2 == 0:
            diag.append(coeff[0])
    return diag


def boundary_coefficients(row, j):
    """Differentiate the characteristic formula, including its endpoint."""
    out = [0]*(j+2)
    for k, a in enumerate(row):
        for ell in range(k,j+2):
            out[ell] += (2*j+k+3)*a
    return out


def bareiss_leading(matrix):
    """Return all leading principal determinants from one integer sweep."""
    a = [r[:] for r in matrix]
    prev = 1
    pivots = []
    for k in range(len(a)):
        pivot = a[k][k]
        if pivot <= 0:
            raise ArithmeticError(f"nonpositive leading determinant at size {k+1}")
        pivots.append(pivot)
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                num = a[i][j]*pivot - a[i][k]*a[k][j]
                a[i][j], rem = divmod(num, prev)
                assert rem == 0
            a[i][k] = 0
        prev = pivot
    return pivots


def run(n, size):
    assert size >= 1 and n >= max(7, 2*size)
    rows = table(n)
    sums = [sum(row) for row in rows]
    diag = [row[-1] for row in rows]
    assert sums[:8] == [1,6,81,1806,57447,2399058,124771320,7794139680]
    assert diag[:4] == [1,3,33,666]
    cert = semigroup_coefficients(n)
    for j in range(n+1):
        assert cert[j] == Fraction(diag[j], factorial(3*j+2))
    print(f"PASS: diagonal semigroup coefficients n=0..{n}")
    for j in range(n):
        assert boundary_coefficients(rows[j],j) == rows[j+1]
    print(f"PASS: characteristic boundary coefficients j=0..{n-1}")
    # Reconstruct the stated gamma/beta prefactor independently as a product.
    factor = Fraction(1)
    for j in range(n+1):
        assert factor == Fraction(factorial(3*j+2), 2*factorial(j)*factorial(j+1))
        factor *= 27*Fraction(3*j+4,3)*Fraction(3*j+5,3)/(j+2)
    # From the sphere covariance integral:
    # E[R^2|S0=s] = 1/3 - s^2 + 2s^3/3, and density of S0 is 2s.
    expected_radius_squared = Fraction(1,3)-Fraction(1,2)+Fraction(4,15)
    assert expected_radius_squared == Fraction(1,10)
    assert 27*Fraction(5,3)*Fraction(2,3)*expected_radius_squared == diag[1]
    print(f"PASS: gamma-beta normalization n=0..{n}, covariance check d[1]=3")
    for name, sequence, shifts in [('row sums',sums,(0,1)), ('diagonal',diag,(0,1,2))]:
        for shift in shifts:
            h = [[sequence[i+j+shift] for j in range(size)] for i in range(size)]
            assert len(bareiss_leading(h)) == size
            print(f"PASS: {name}, shift {shift}, leading Hankel determinants sizes 1..{size}")
    print("Finite arithmetic checks only. The all-orders argument is in proof.md.")


if __name__ == '__main__':
    run(int(argv[1]) if len(argv)>1 else 82,
        int(argv[2]) if len(argv)>2 else 41)
