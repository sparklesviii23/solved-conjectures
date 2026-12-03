"""Polynomial multiplication in the basis 1, α, α² with α³=2."""
def multiply(left, right, modulus):
    coefficients = [0, 0, 0]
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            carry, degree = divmod(i + j, 3)
            coefficients[degree] += a * b * 2**carry
    return tuple(c % modulus for c in coefficients)
