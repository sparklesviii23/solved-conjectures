"""All parameter jets and the quadratic extension module for q = 2."""

from itertools import product


def rank(vectors):
    pivots = {}
    for value in vectors:
        while value:
            i = value.bit_length()
            if i not in pivots:
                pivots[i] = value
                break
            value ^= pivots[i]
    return len(pivots)


def parameter_test(degree):
    basis = [(a, d - a) for d in range(degree + 1) for a in range(d + 1)]
    bits = {m: 1 << i for i, m in enumerate(basis)}

    def multiples(v):
        out = []
        for c, d in basis:
            u = 0
            for a, b in basis:
                if v & bits[a, b]:
                    u ^= bits.get((a + c, b + d), 0)
            out.append(u)
        return out

    f = bits[2, 1] ^ bits[1, 2]
    base = multiples(f)
    top = [bits[m] for m in basis if sum(m) == degree]
    if degree == 3:
        # All jets in (x,y) modulo its fourth power, including zero.
        for t in range(0, 1 << len(basis), 2):
            ideal = base + multiples(t)
            assert rank(ideal + top) > rank(ideal)
        print("Degree-three jets with a surviving cubic:", 1 << (len(basis) - 1))
    else:
        ideal = base + multiples(bits[1, 0] ^ bits[0, 2])
        assert rank(ideal + top) == rank(ideal)
        print("All quartics vanish for t = x + y^2 modulo degree five.")


parameter_test(3)
parameter_test(4)


# M = F4[y]/y^3, alpha^2 = alpha + 1 and x = alpha y.
def x(v):
    a, b, _ = v
    return (0, (0, 2, 3, 1)[a], (0, 2, 3, 1)[b])


def y(v):
    return (0, v[0], v[1])


space = set(product(range(4), repeat=3))
for v in space:
    assert x(y(v)) == y(x(v))
    assert x(x(y(v))) == x(y(y(v)))
sizes = []
for _ in range(4):
    sizes.append(len(space))
    u, w = {x(v) for v in space}, {y(v) for v in space}
    space = {(a ^ d, b ^ e, c ^ f) for a, b, c in u for d, e, f in w}
assert sizes == [64, 16, 4, 1]
print("Cardinalities of M, mM, m^2 M, m^3 M:", sizes)
