"""Exact Green kernel checks for Question 9.6.3. Letters are signed integers."""

from collections import defaultdict
from fractions import Fraction


def inv(word):
    return tuple(-a for a in word[::-1])


def red(*parts):
    result = []
    for word in parts:
        for i in word:
            if result and result[-1] == -i:
                result.pop()
            else:
                result.append(i)
    return tuple(result)


def power(letter, k):
    return (letter if k >= 0 else -letter,) * abs(k)


def apply(phi, word):
    return red(*(phi[i] if i > 0 else inv(phi[-i]) for i in word))


def ab(word, n=3):
    return tuple(word.count(i) - word.count(-i) for i in range(1, n + 1))


def action(k):
    # The free basis is a, b' = bt^(-k), c.
    def base(s):
        return {1: (1,), 2: (2,) + power(1, s)}

    w = red(*(apply(base(i * k), (2,)) for i in range(4)))
    r = apply(base(-4 * k), red(inv(w), apply(base(1), w)))
    u = apply(base(1), inv(r))
    phi = base(1)
    psi = base(-1)
    phi[3] = red((3,), u)
    psi[3] = red((3,), inv(apply(psi, u)))
    assert ab(phi[3]) == (-4, 0, 1)
    return phi, psi


def change_lift(phi, psi, z):
    # a -> z alpha(a) z^(-1), and the corresponding inverse.
    f = {a: red(z, w, inv(z)) for a, w in phi.items()}
    g = {a: apply(psi, red(inv(z), (a,), z)) for a in phi}
    return f, g


def energy(phi, psi):
    n = len(phi)
    q = 2 * n - 1
    edge = {a: defaultdict(int) for a in phi}
    for a, w in phi.items():
        assert apply(psi, w) == (a,) and apply(phi, psi[a]) == (a,)
        for i, b in enumerate(w):
            prefix = w[: i + int(b < 0)]
            x = apply(psi, inv(prefix))
            edge[abs(b)][x, a] += 1 if b > 0 else -1
    total = Fraction()
    for row in edge.values():
        p = defaultdict(int)
        norm = 0
        for (x, a), coeff in row.items():
            norm += coeff**2
            p[x] -= coeff
            p[red(x, (a,))] += coeff
        p = {x: v for x, v in p.items() if v}
        correction = Fraction()
        for x, m in p.items():
            for y, l in p.items():
                distance = len(red(inv(x), y))
                correction += Fraction(m * l * q, (q * q - 1) * q**distance)
        assert 0 <= correction <= norm
        total += norm - correction
    return total


def retraction(d):
    # Shifted t_i for b -> b t^d. Kill odd t_i in the retraction.
    tail = red(*(power(1 + i, d) for i in (3, 2, 1, 0)))
    raw = red((1, 1), inv(tail), (-5,), tail)
    w = red(tuple(a for a in raw if abs(a) % 2))
    while w and w[0] == -w[-1]:
        w = w[1:-1]
    assert len(w) == 3 + 2 * abs(d)


if __name__ == "__main__":
    for n in range(2, 7):
        ident = {i: (i,) for i in range(1, n + 1)}
        assert energy(ident, ident) == n - 1
        assert energy(*change_lift(ident, ident, (1, 2, -1))) == n - 1
    print("Identity and inner actions checked in ranks 2 through 6.")
    for k in range(-8, 9):
        f, g = action(k)
        val = energy(f, g)
        assert val == energy(*change_lift(f, g, (1, -2, 1)))
        print(
            f"k={k:3}: fixed-basis energy ~ {float(val):.6f}, ordinary c column {ab(f[3])}"
        )
    for d in range(-100, 101):
        retraction(d)
    print("201 cyclic length checks for the shear.")
