"""Rational replay of a triple-dependent polar-mixture obstruction."""
from fractions import Fraction as F
import gzip
import importlib.util
from itertools import combinations
import json
from pathlib import Path


def archived_core():
    try:
        import archived_clock_primal
        return archived_clock_primal
    except ModuleNotFoundError as error:
        if error.name != "archived_clock_primal":
            raise
    path = Path(__file__).resolve().parents[2] / "qutrit-clock-84-test/cert/verify_primal.py"
    spec = importlib.util.spec_from_file_location("archived_clock_primal", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


R = archived_core()
I = R.identity()
ZERO = R.scale(0, I)
NOISE = R.scale(F(1, 3), I)
TRIPLES = tuple(combinations(range(9), 3))


def require(condition, what):
    if not condition:
        raise ValueError(what)


def decode(encoded, denominator):
    a, b, c, d, e, f = R.from_tokens(encoded, denominator)
    require(all(x.im == 0 for x in (a, d, f)), "real diagonal")
    return [[a, b, c], [b.conj(), d, e], [c.conj(), e.conj(), f]]


def locally_normalize(matrices):
    trace_one = [
        R.add(Q, R.scale((1 - R.trace(Q).re) / 3, I))
        for Q in matrices
    ]
    excess = R.scale(F(1, 3), R.sub(R.matrix_sum(trace_one), I))
    return [R.sub(Q, excess) for Q in trace_one]


def sphere_round(matrix, denominator):
    return [
        [R.Complex(F(round(z.re * denominator), denominator),
                   F(round(z.im * denominator), denominator)) for z in row]
        for row in matrix
    ]


def masses_of(P, eps):
    determinants = {
        triple: R.det3(R.matrix_sum(P[i] for i in triple)).re
        for triple in TRIPLES
    }
    require(all(81*eps < D <= 1 for D in determinants.values()), "independent archived triples")
    masses = dict.fromkeys(TRIPLES, F(0))
    total = F(0)
    for first in TRIPLES:
        if first[0] != 0:
            continue
        rest = sorted(set(range(9)).difference(first))
        for tail in combinations(rest[1:], 2):
            second = rest[0], *tail
            third = tuple(i for i in rest if i not in second)
            weight = determinants[first] * determinants[second] * determinants[third]
            total += weight
            for triple in (first, second, third):
                masses[triple] += weight
    require(total > 2 and 68040*eps < 1, "partition normalizer bound")
    return {triple: value / total for triple, value in masses.items()}


def approximate_polar(X0, roots, eps):
    b = F(1, 12000)
    denominator = 10**12
    centers = {}
    worst_error = F(0)
    ray_error = [abs(R.inner(x, x).re - 1) + 2*eps for x in X0]
    require(len(roots) == 84, "root count")
    for triple, encoded in zip(TRIPLES, roots):
        X = [X0[i] for i in triple]
        perturbation = sum(ray_error[i] for i in triple)
        require(R.frob_up(X) < 2, "nominal ray norm")
        B = decode(encoded, 10**15)
        R.positive_definite(R.sub(B, R.scale(b, I)))
        residual = R.frob_up(R.sub(R.dot(X, R.dagger(X)), R.dot(B, B))) + 4*perturbation
        error = residual / b**2 + perturbation/b
        Q = []
        for u in R.dot(R.invert(B), X):
            outer = [[x * y.conj() for y in u] for x in u]
            Q.append(sphere_round(outer, denominator))
        for i, old, new in zip(triple, Q, locally_normalize(Q)):
            centers[triple, i] = new
            worst_error = max(worst_error, (2 + error)*error + F(3, denominator)
                              + R.frob_up(R.sub(new, old)))
    return centers, worst_error


def inverse_laplacian(masses):
    return R.invert([
        [F(i == j) - sum(m for triple, m in masses.items() if i in triple and j in triple)/3
         for j in range(8)]
        for i in range(8)
    ])


def apply_inverse(inverse, rhs):
    return [
        R.matrix_sum(R.scale(coefficient, matrix) for coefficient, matrix in zip(row, rhs))
        for row in inverse
    ] + [ZERO]


def uncenter(Y, triple, i):
    return R.sub(Y[i], R.scale(F(1, 3), R.matrix_sum(Y[j] for j in triple)))


def pairing(A, B):
    value = sum(A[i][j] * B[j][i] for i in range(3) for j in range(3))
    require(value.im == 0, "Hermitian pairing")
    return value.re


def dual_bound(tests, nominal_P, masses, inverse, polar):
    weights = {}
    total = sum(row[3] for row in tests)
    require(total > 0 and all(row[3] >= 0 for row in tests), "nonnegative dual weights")
    for triple, i, vector, weight in tests:
        triple = tuple(triple)
        require(i in triple and triple in masses, "dual slot")
        key = triple, i
        W = R.scale(F(weight, total), R.projector(R.from_tokens(vector, 1)))
        weights[key] = R.add(weights.get(key, ZERO), W)
    incidence_adjoint = [ZERO for _ in range(9)]
    for (triple, i), W in weights.items():
        for j in triple:
            incidence_adjoint[j] = R.add(incidence_adjoint[j], R.scale(F(i == j) - F(1, 3), W))
    Z = apply_inverse(inverse, incidence_adjoint)
    centered_target = [R.scale(F(3, 4), R.sub(P, NOISE)) for P in nominal_P]
    bound = F(1, 3) + sum(pairing(A, B) for A, B in zip(Z, centered_target))
    for triple, mass in masses.items():
        coefficient = F(0)
        for i in triple:
            W = weights.get((triple, i), ZERO)
            B = R.sub(W, R.scale(mass, Z[i]))
            coefficient += pairing(B, R.sub(polar[triple, i], NOISE))
        bound += max(F(0), coefficient)
    return bound


def transported_error(inverse_norm, eps_mass, eps_projector, eps_baseline):
    # Each entry of the pinned L difference is bounded by 28 eps_mass / 3.
    step = 80*eps_mass
    require(inverse_norm*step < F(1, 2), "pinned inverse stability")
    rhs = eps_baseline + 56*eps_mass + eps_projector
    change = 2*inverse_norm*(rhs + step*inverse_norm*3)
    return eps_baseline + 2*change


def verify_primal(primal, P, masses, inverse, error):
    require(len(primal) == 252, "primal slot count")
    table = {}
    for j, triple in enumerate(TRIPLES):
        Q = locally_normalize([decode(A, 10**10) for A in primal[3*j:3*j+3]])
        for i, A in zip(triple, Q):
            R.positive_definite(A)
            table[triple, i] = A
    desired = [R.add(R.scale(F(3, 4), A), R.scale(F(1, 4), NOISE)) for A in P]
    marginal = [
        R.matrix_sum(R.scale(m, table[triple, i]) for triple, m in masses.items() if i in triple)
        for i in range(9)
    ]
    Y = apply_inverse(inverse, [R.sub(have, want) for have, want in zip(marginal, desired)])
    for (triple, i), A in table.items():
        corrected = R.sub(A, uncenter(Y, triple, i))
        R.positive_definite(R.sub(corrected, R.scale(F(3, 100) + error, I)))


def verify():
    path = Path(__file__).with_name("triple-specific.json.gz")
    data = json.loads(gzip.decompress(__loader__.get_data(str(path))))
    frame = data["frame"]
    P0, eps = R.frame_certificate(frame)
    X0 = [R.from_tokens(row, frame["rays_denom"]) for row in frame["rays"]]
    masses = masses_of(P0, eps)
    Q0, eps_Q = approximate_polar(X0, data["roots"], eps)
    require(eps_Q < F(1, 1000), "polar enclosure")
    inverse = inverse_laplacian(masses)
    gain = R.inf_norm(inverse)
    eps_mass = 100000*eps
    upper = dual_bound(data["tests"], P0, masses, inverse, Q0)
    error = transported_error(gain, eps_mass, eps, eps_Q)
    require(upper + error < F(-2, 1000), "all triple-dependent polar mixtures fail")
    verify_primal(data["primal"], P0, masses, inverse, transported_error(gain, eps_mass, eps, F(0)))
    print("explicit two-pair: all triple-specific polar mixtures have a Rayleigh quotient < -1/500")
    print("explicit two-pair: unrestricted fixed-marginal PSD slack > 3/100 at visibility 3/4")


if __name__ == "__main__":
    verify()
