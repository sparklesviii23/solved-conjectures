"""Exact Wall-Sink recurrence replay. Run with Python 3.9+."""
from math import gcd


def mex(options):
    mask = 0
    for value in options:
        mask |= 1 << value
    value = 0
    while mask & (1 << value):
        value += 1
    return value


def period(a, b):
    delta = b - a
    d = delta % (2 * a)
    if d <= a:
        return 3 * a + 2 * delta - d, True
    return a * (a + 2 * delta + d) // gcd(a, d), False


def sequences(a, b, p):
    moves = (a, b, a + b)
    wall = []
    sink = [0]   # literal terminal heap 0; never used as a period representative
    for x in range(p + a + b):
        wall.append(mex(wall[x - d] for d in moves if x >= d))
        sink.append(mex(sink[x + 1 - d] if x + 1 > d else 0 for d in moves))
    return wall, sink


def verify(a, b):
    p, linear = period(a, b)
    c = a + b
    wall, sink = sequences(a, b, p)
    # Once c earlier values agree under a p-shift, deterministic recurrence
    # extends the agreement to all later heaps in each convention.
    assert wall[:c] == wall[p:p + c]
    assert sink[1:c + 1] == sink[p + 1:p + c + 1]
    sigma = (2, 1, 0, 3)
    assert all(wall[x] == sigma[sink[(-b - x - 1) % p + 1]] for x in range(p))
    assert all(wall[x] == (x // a) % 2 for x in range(b))
    assert all(wall[x] == 2 - (x // a) % 2 for x in range(b, c))
    return p, linear


def main():
    pairs = linear = residues = 0
    for a in range(1, 46):
        for b in range(a + 1, 101):
            p, is_linear = verify(a, b)
            pairs += 1
            linear += is_linear
            residues += p
    a, b = 2, 5
    p, _ = period(a, b)
    wall, sink = sequences(a, b, p)
    sigma = (2, 1, 0, 3)
    assert any(wall[x] != sigma[sink[(-b - x) % p + 1]] for x in range(p))
    assert any(wall[x] != sink[(-b - x - 1) % p + 1] for x in range(p))
    print(f"PASS: {pairs:,} rulesets ({linear:,} linear, {pairs-linear:,} quadratic), "
          f"{residues:,} residues; phase and swap controls rejected")


if __name__ == "__main__":
    main()
