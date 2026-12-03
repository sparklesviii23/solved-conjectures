"""Exact rational transport replay. Standard library only."""
from fractions import Fraction
from itertools import combinations, product
import json
from pathlib import Path

ZERO = (Fraction(0),) * 9
I = tuple(Fraction(int(i % 4 == 0)) for i in range(9))
VISIBILITY = Fraction(3, 4)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(*matrices):
    return tuple(sum(entries) for entries in zip(*matrices))


def scale(coefficient, matrix):
    return tuple(coefficient * x for x in matrix)


def subtract(first, second):
    return add(first, scale(-1, second))


def determinant(a):
    return (
        a[0] * (a[4] * a[8] - a[5] * a[7])
        - a[1] * (a[3] * a[8] - a[5] * a[6])
        + a[2] * (a[3] * a[7] - a[4] * a[6])
    )


def ray_projector(ray):
    return tuple(a * b for a, b in product(ray, repeat=2))


def transpose(matrix):
    return tuple(matrix[3 * j + i] for i in range(3) for j in range(3))


def multiply(first, second):
    return tuple(sum(first[3 * i + k] * second[3 * k + j] for k in range(3))
                 for i in range(3) for j in range(3))


def row_norm(matrix):
    return max(sum(abs(entry) for entry in matrix[i:i + 3]) for i in range(0, 9, 3))


def partitions(triples):
    labels = set(range(9))
    for first in triples:
        if first[0] == 0:
            rest = sorted(labels.difference(first))
            for tail in combinations(rest[1:], 2):
                second = rest[0], *tail
                third = tuple(i for i in rest if i not in second)
                yield first, second, third


def marginals(rays):
    determinants = {
        triple: determinant(sum((rays[i] for i in triple), ())) ** 2
        for triple in combinations(range(9), 3)
    }
    marginal = dict.fromkeys(determinants, Fraction(0))
    count = 0
    for first, second, third in partitions(determinants):
        weight = determinants[first] * determinants[second] * determinants[third]
        for triple in (first, second, third):
            marginal[triple] += weight
        count += 1
    require(count == 280, "partition count")
    total = sum(marginal.values()) / 3
    require(total > 0, "positive partition sum")
    return {triple: mass / total for triple, mass in marginal.items() if mass}


def solve(coefficients, rhs):
    """Rational elimination with multiple right-hand sides."""
    size = len(coefficients)
    rows = [list(first + second) for first, second in zip(coefficients, rhs)]
    for k in range(size):
        pivot = next(r for r in range(k, size) if rows[r][k])
        rows[k], rows[pivot] = rows[pivot], rows[k]
        rows[k] = [entry / rows[k][k] for entry in rows[k]]
        for row in rows[:k] + rows[k + 1:]:
            coefficient = row[k]
            row[k:] = [a - coefficient * b for a, b in zip(row[k:], rows[k][k:])]
    return [tuple(row[size:]) for row in rows]


def trace(matrix):
    return matrix[0] + matrix[4] + matrix[8]


def target(projectors):
    return [add(scale(VISIBILITY, projector), scale((1 - VISIBILITY) / 3, I))
            for projector in projectors]


def cooccurrence(masses):
    return [
        tuple(sum((mass for triple, mass in masses.items() if i in triple and j in triple), Fraction(0))
              for j in range(9))
        for i in range(9)
    ]


def label_marginal(table, masses, i):
    return add(*(scale(mass, table[triple, i]) for triple, mass in masses.items() if i in triple))


def verify_local(table, masses):
    for triple in masses:
        row = [table[triple, i] for i in triple]
        require(add(*row) == I, f"triple sum {triple}")
        for matrix in row:
            require(trace(matrix) == 1, f"trace {triple}")
            require(all(matrix[3 * i + j] == matrix[3 * j + i]
                        for i in range(3) for j in range(3)), f"symmetry {triple}")


def verify_marginal(table, masses, desired):
    for i in range(9):
        require(label_marginal(table, masses, i) == desired[i], f"label sum {i}")


def pinned_laplacian(masses):
    M = cooccurrence(masses)
    require(all(M[i][i] == 1 and sum(M[i]) == 3 for i in range(9)), "incidence mass")
    return [tuple(Fraction(int(i == j)) - M[i][j] / 3 for j in range(8))
            for i in range(8)]


def transport(baseline, masses, desired):
    errors = [subtract(label_marginal(baseline, masses, i), desired[i]) for i in range(9)]
    require(add(*errors) == ZERO, "zero-sum error")
    potentials = solve(pinned_laplacian(masses), errors[:8]) + [ZERO]
    return {
        (triple, i): subtract(baseline[triple, i], subtract(
            potentials[i], scale(Fraction(1, 3), add(*(potentials[j] for j in triple)))
        ))
        for triple in masses for i in triple
    }


def positive_definite(matrix):
    """Sylvester criterion for a symmetric three-by-three matrix."""
    return matrix[0] > 0 and matrix[0] * matrix[4] > matrix[1] * matrix[3] and determinant(matrix) > 0


def rayleigh(matrix, vector):
    return sum(v * w * entry for (v, w), entry in zip(product(vector, repeat=2), matrix))


def reducible():
    rows = [(1, 0, 0), (0, 1, 0)] * 2 + [
        (Fraction(3, 5), Fraction(4, 5), 0),
        (Fraction(-4, 5), Fraction(3, 5), 0),
    ] + [(0, 0, 1)] * 3
    rays = [tuple(map(Fraction, ray)) for ray in rows]
    P = [ray_projector(ray) for ray in rays]
    require(all(trace(p) == 1 for p in P) and add(*P) == scale(3, I), "rational tight frame")
    masses = marginals(rays)
    require(len(masses) == 39, "reducible support")
    plane = subtract(I, P[6])
    polar = {}
    for triple in masses:
        a, b, c = triple
        require(a < b < 6 <= c, "plane and orthogonal line")
        sine = abs(rays[a][0] * rays[b][1] - rays[a][1] * rays[b][0])
        polar[triple, a] = scale(Fraction(1, 2), add(plane, scale(1 / sine, subtract(P[a], P[b]))))
        polar[triple, b] = subtract(plane, polar[triple, a])
        polar[triple, c] = P[c]
    verify_local(polar, masses)
    desired = target(P)
    pure = transport(polar, masses, desired)
    verify_local(pure, masses)
    verify_marginal(pure, masses, desired)
    witness = rayleigh(pure[(0, 5, 6), 5], (2, 1, 0)) / 5
    require(witness < Fraction(-1, 25), "negative transported polar Rayleigh quotient")

    mixed = {
        key: add(scale(Fraction(18, 25), matrix), scale(Fraction(7, 75), I))
        for key, matrix in polar.items()
    }
    feasible = transport(mixed, masses, desired)
    verify_local(feasible, masses)
    verify_marginal(feasible, masses, desired)
    slack = Fraction(1, 100)
    require(all(positive_definite(subtract(matrix, scale(slack, I)))
                for matrix in feasible.values()), "uniform mixture PSD slack")

    kernel = {key: subtract(feasible[key], value) for key, value in pure.items()}
    require(all(trace(matrix) == 0 for matrix in kernel.values()), "kernel trace")
    require(all(add(*(kernel[triple, i] for i in triple)) == ZERO
                for triple in masses), "kernel triples")
    verify_marginal(kernel, masses, [ZERO] * 9)
    require(rayleigh(kernel[(0, 5, 6), 5], (2, 1, 0)) / 5 > Fraction(1, 25),
            "kernel improves negative direction")
    print(f"explicit reducible: pure polar/clock Rayleigh quotient {witness} < -1/25")
    print("explicit reducible: 7/25 isotropic mixture has normalized PSD slack > 1/100")


def quaternion_rows(q):
    a, b, c, d = q
    norm = a*a + b*b + c*c + d*d
    matrix = (
        a*a+b*b-c*c-d*d, 2*(b*c-a*d), 2*(b*d+a*c),
        2*(b*c+a*d), a*a-b*b+c*c-d*d, 2*(c*d-a*b),
        2*(b*d-a*c), 2*(c*d+a*b), a*a-b*b-c*c+d*d,
    )
    return tuple(tuple(Fraction(x, norm) for x in matrix[i:i + 3]) for i in range(0, 9, 3))


def approximate_polar(rays, masses, root_matrices):
    """Return exactly locally normalized rational centers and an operator error."""
    require(len(root_matrices) == len(masses), "number of root proposals")
    denominator = 10**12
    b = Fraction(1, 40)
    max_error = Fraction(0)
    centers = {}
    for triple, entries in zip(masses, root_matrices):
        a, c, d, e, f, g = (Fraction(x, denominator) for x in entries)
        B = (a, c, d, c, e, f, d, f, g)
        require(positive_definite(subtract(B, scale(b, I))), "root lower eigenvalue")
        X = sum((rays[i] for i in triple), ())
        residual = row_norm(subtract(multiply(X, transpose(X)), multiply(B, B)))
        orthogonal_error = residual / b**2
        rows = solve([B[i:i + 3] for i in range(0, 9, 3)],
                     [X[i:i + 3] for i in range(0, 9, 3)])
        rounded = [
            tuple(Fraction(round(x * denominator), denominator) for x in ray_projector(row))
            for row in rows
        ]
        unit_trace = [add(q, scale((1 - trace(q)) / 3, I)) for q in rounded]
        sum_error = scale(Fraction(1, 3), subtract(add(*unit_trace), I))
        for i, raw, unit in zip(triple, rounded, unit_trace):
            centered = subtract(unit, sum_error)
            centers[triple, i] = centered
            max_error = max(max_error,
                            (2 + orthogonal_error) * orthogonal_error
                            + Fraction(3, 2 * denominator)
                            + row_norm(subtract(centered, raw)))
    verify_local(centers, masses)
    return centers, max_error


def transport_gain(masses):
    identity = [tuple(Fraction(int(i == j)) for j in range(8)) for i in range(8)]
    inverse = solve(pinned_laplacian(masses), identity) + [(Fraction(0),) * 8]
    return 1 + max(
        sum(abs(x) for x in subtract(inverse[i], scale(
            Fraction(1, 3), add(*(inverse[j] for j in triple))
        )))
        for triple in masses for i in triple
    )


def uniform_mixture(proposal):
    rays = tuple(I[i:i + 3] for i in range(0, 9, 3)) + sum(
        (quaternion_rows(q) for q in proposal["quaternions"]), ()
    )
    P = [ray_projector(ray) for ray in rays]
    require(all(trace(p) == 1 for p in P) and add(*P) == scale(3, I), "quaternion tight frame")
    masses = marginals(rays)
    require(len(masses) == 84, "quaternion full-spark frame")
    desired = target(P)
    polar, local_error = approximate_polar(rays, masses, proposal["root_matrices"])
    transported_error = local_error * transport_gain(masses)
    require(transported_error < Fraction(1, 100000), "transport enclosure")
    noise = {key: scale(Fraction(1, 3), I) for key in polar}
    pure = transport(polar, masses, desired)
    isotropic = transport(noise, masses, desired)
    tests = proposal["uniform_tests"]
    total = sum(row[3] for row in tests)
    require(total > 0 and all(row[3] > 0 for row in tests), "positive witness weights")
    bound = []
    for table in (pure, isotropic):
        bound.append(sum(
            Fraction(weight, total * sum(x*x for x in vector))
            * rayleigh(table[tuple(triple), label], vector)
            for triple, label, vector, weight in tests
        ))
    require(max(bound) + transported_error < Fraction(-7, 100), "all uniform mixtures fail")

    coefficients = proposal["polar_coefficients"]
    require(len(coefficients) == 84 and all(0 <= x <= 10**8 for x in coefficients),
            "triple-specific mixture coefficients")
    mixed = {}
    for triple, weight in zip(masses, coefficients):
        coefficient = Fraction(weight, 10**8)
        for i in triple:
            key = triple, i
            mixed[key] = add(scale(coefficient, polar[key]), scale(1 - coefficient, noise[key]))
    passing = transport(mixed, masses, desired)
    verify_local(passing, masses)
    verify_marginal(passing, masses, desired)
    floor = Fraction(1, 100) + transported_error
    require(all(positive_definite(subtract(matrix, scale(floor, I)))
                for matrix in passing.values()), "triple-specific mixture PSD slack")
    print("explicit full spark: every uniform polar mixture has a Rayleigh quotient < -7/100")
    print("explicit full spark: one triple-specific polar mixture has normalized PSD slack > 1/100")


def verify():
    reducible()
    data_path = Path(__file__).with_name("mixed-obstruction.json")
    uniform_mixture(json.loads(__loader__.get_data(str(data_path))))


if __name__ == "__main__":
    verify()
