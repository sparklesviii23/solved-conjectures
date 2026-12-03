"""Verify the rational Weyl orbit's full primal and matrix witness certificates."""

from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt
import gzip
import json
from pathlib import Path


@dataclass(frozen=True)
class Q:
    """a + b sqrt(-3), with exact rational coefficients."""

    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        return Q(self.a + other.a, self.b + other.b)

    def __sub__(self, other):
        return Q(self.a - other.a, self.b - other.b)

    def __mul__(self, other):
        return Q(self.a * other.a - 3 * self.b * other.b,
                 self.a * other.b + self.b * other.a)

    def scale(self, factor):
        return Q(self.a * factor, self.b * factor)

    def conjugate(self):
        return Q(self.a, -self.b)

    def squared_abs(self):
        return self.a**2 + 3*self.b**2


def mat(fn):
    return tuple(tuple(fn(i, j) for j in range(3)) for i in range(3))


ZERO = mat(lambda i, j: Q())
I = mat(lambda i, j: Q(F(i == j)))
OMEGA = (Q(F(1)), Q(F(-1, 2), F(1, 2)), Q(F(-1, 2), F(-1, 2)))
TRIPLES = tuple(combinations(range(9), 3))
INDEX = {triple: i for i, triple in enumerate(TRIPLES)}
PARTITIONS = []
for t in TRIPLES:
    if t[0]:
        continue
    complement = sorted(set(range(9)) - set(t))
    for pair in combinations(complement[1:], 2):
        u = (complement[0], *pair)
        v = tuple(sorted(set(complement) - set(u)))
        PARTITIONS.append(tuple(INDEX[x] for x in (t, u, v)))


def add(A, B):
    return mat(lambda i, j: A[i][j] + B[i][j])


def sub(A, B):
    return mat(lambda i, j: A[i][j] - B[i][j])


def scale(A, value):
    return mat(lambda i, j: A[i][j].scale(value))


def trace(A):
    tr = sum_q(A[i][i] for i in range(3))
    require(tr.b == 0, "complex trace")
    return tr.a


def sum_q(elements):
    value = Q()
    for x in elements:
        value = value + x
    return value


def sum_matrices(elements):
    value = ZERO
    for x in elements:
        value = add(value, x)
    return value


def trace_pair(A, B):
    z = sum_q(A[i][j] * B[j][i] for i in range(3) for j in range(3))
    require(z.b == 0, "complex pairing")
    return z.a


def det(A):
    terms = []
    for p in permutations(range(3)):
        inversions = sum(p[i] > p[j] for i in range(3) for j in range(i+1, 3))
        terms.append((A[0][p[0]] * A[1][p[1]] * A[2][p[2]]).scale((-1)**inversions))
    return sum_q(terms)


def require(statement, message):
    if not statement:
        raise ValueError(message)


def check_psd(A, context):
    require(all(A[i][j] == A[j][i].conjugate() for i in range(3) for j in range(3)),
            f"non-Hermitian matrix at {context}")
    require(all(A[i][i].a >= 0 for i in range(3)), f"negative diagonal at {context}")
    require(all(A[i][i].a * A[j][j].a >= A[i][j].squared_abs()
                for i, j in combinations(range(3), 2)), f"negative two-minor at {context}")
    determinant = det(A)
    require(determinant.b == 0 and determinant.a >= 0, f"negative determinant at {context}")


def read_hermitian(values, denominator, traceless=False):
    """Read diagonal entries then the real/imaginary field coefficients above the diagonal."""
    require(len(values) == (8 if traceless else 9), "invalid Hermitian encoding")
    entries = [Q(F(value, denominator)) for value in values[:2 if traceless else 3]]
    if traceless:
        entries.append(Q(-sum(value.a for value in entries)))
    off = iter(values[2 if traceless else 3:])
    A = [[Q() for _ in range(3)] for _ in range(3)]
    for i, entry in enumerate(entries):
        A[i][i] = entry
    for i, j in combinations(range(3), 2):
        A[i][j] = Q(F(next(off), denominator), F(next(off), denominator))
        A[j][i] = A[i][j].conjugate()
    return tuple(map(tuple, A))


def rational_orbit(fiducial):
    """The 9 row vectors are unnormalized. Their common squared norm is rational."""
    require(len(fiducial) == 3, "invalid fiducial dimension")
    f = [Q(F(a), F(b)) for a, b in fiducial]
    rays = [tuple(f[(i-p)%3] * OMEGA[(q*(i-p))%3] for i in range(3))
            for p in range(3) for q in range(3)]
    norm_squared = sum(z.squared_abs() for z in f)
    require(norm_squared > 0, "zero fiducial")
    projectors = [mat(lambda i, j: (r[i] * r[j].conjugate()).scale(1/norm_squared))
                  for r in rays]
    require(all(trace(p) == 1 for p in projectors), "nonunit ray")
    require(sum_matrices(projectors) == scale(I, 3), "frame is not tight")
    determinants = [det(tuple(rays[i] for i in t)).squared_abs()/norm_squared**3
                    for t in TRIPLES]
    require(min(determinants) > F(1, 500), "fixture does not meet its full-spark bound")
    weights = [determinants[a] * determinants[b] * determinants[c]
               for a, b, c in PARTITIONS]
    require(min(weights) > F(9, 10**9), "fixture misses its minimum partition-weight bound")
    return projectors, weights


def marginals(probabilities):
    out = [F(0) for _ in TRIPLES]
    for p, indices in zip(probabilities, PARTITIONS, strict=True):
        for t in indices:
            out[t] += p
    require(all(sum(out[t] for t, triple in enumerate(TRIPLES) if i in triple) == 1
                for i in range(9)), "invalid partition marginals")
    return out


def weight_bounds(weights, mode):
    """Return rational lower/upper bounds on unnormalized partition weights."""
    if mode == "1":
        return [(w, w) for w in weights]
    if mode == "2":
        return [(w*w, w*w) for w in weights]
    require(mode == "1/2", f"unknown mode {mode}")
    unit = 10**24
    bounds = []
    for weight in weights:
        n = isqrt(weight.numerator * unit**2 // weight.denominator)
        lo = F(n, unit)
        hi = lo if lo**2 == weight else F(n+1, unit)
        require(lo**2 <= weight <= hi**2, "bad square-root envelope")
        bounds.append((lo, hi))
    return bounds


def primal_masses(weights, mode, certificate):
    if mode == "adaptive":
        integer_weights = certificate["weights"]
        require(all(isinstance(w, int) and w >= 0 for w in integer_weights), "invalid adaptive weights")
        positive_sum = sum(integer_weights)
        require(positive_sum > 0, "no positive adaptive weight")
        return marginals(F(w, positive_sum) for w in integer_weights), [F(0)]*len(TRIPLES)
    bounds = weight_bounds(weights, mode)
    lo = sum(a for a, b in bounds)
    hi = sum(b for a, b in bounds)
    require(lo > 0, "zero weight normalization")
    mid = [a+b for a, b in bounds]
    value = marginals(x/sum(mid) for x in mid)
    errs = [F(0)]*len(TRIPLES)
    for (a, b), indices in zip(bounds, PARTITIONS):
        for t in indices:
            errs[t] += b/lo-a/hi
    return value, errs


def verify_primal(projectors, weights, mode, c, denominator, lower):
    masses, errors = primal_masses(weights, mode, c)
    effects = []
    for m, block in zip(masses, c["primal"], strict=True):
        value = scale(I, m/3)
        x, y = (read_hermitian(data, denominator, traceless=True) for data in block)
        effects.append([add(value, x), add(value, y), sub(value, add(x, y))])
    target = [add(scale(I, (1-lower)/3), scale(p, lower)) for p in projectors]

    def marginal(i):
        return sum_matrices(effects[t][triple.index(i)]
                            for t, triple in enumerate(TRIPLES) if i in triple)

    # Route eight independent traceless residuals directly to label 8.
    # The ninth residual then vanishes by the total-matrix constraint.
    for i in range(8):
        delta = sub(target[i], marginal(i))
        require(trace(delta) == 0, f"traceful marginal residual at {i}")
        t = max((j for j, triple in enumerate(TRIPLES) if i in triple and 8 in triple),
                key=masses.__getitem__)
        a = TRIPLES[t].index(i)
        effects[t][a] = add(effects[t][a], delta)
        effects[t][2] = sub(effects[t][2], delta)

    require(all(marginal(i) == target[i] for i in range(9)), "incorrect primal marginal")
    for t, (m, err, block) in enumerate(zip(masses, errors, effects, strict=True)):
        require(sum_matrices(block) == scale(I, m), f"incorrect triple sum at {t}")
        for a, effect in enumerate(block):
            require(trace(effect) == m, f"incorrect effect trace at {(t,a)}")
            check_psd(sub(effect, scale(I, err/3)), (mode, "primal", t, a))


def verify_dual(projectors, weights, mode, c, denominator, upper):
    W = [read_hermitian(x, denominator, traceless=True) for x in c["witness"]]
    require(len(W) == 9 and all(trace(w) == 0 for w in W), "invalid witness")
    slope = sum(trace_pair(w, p) for w, p in zip(W, projectors))
    require(slope > 0, "nonpositive witness slope")
    scores = []
    for t, (labels, item) in enumerate(zip(TRIPLES, c["support"], strict=True)):
        H = read_hermitian(item[0], denominator)
        d = [F(x, denominator) for x in item[1]]
        require(len(d) == 3, "invalid support shift count")
        for a, label in enumerate(labels):
            slack = sub(add(H, scale(I, d[a])), W[label])
            check_psd(slack, (mode, "dual", t, a))
        scores.append(trace(H) + sum(d))
    scores = [sum(scores[t] for t in partition) for partition in PARTITIONS]
    if mode == "adaptive":
        require(max(scores) < upper * slope, "adaptive witness misses claimed bound")
    else:
        # Using signed scores avoids dividing interval expressions.
        bounds = weight_bounds(weights, mode)
        gaps = [score - upper*slope for score in scores]
        numerator_upper = sum(g*(b if g >= 0 else a)
                              for g, (a, b) in zip(gaps, bounds))
        require(numerator_upper < 0, "fixed witness misses claimed bound")
    return W


def witness_affine_rank(W):
    """Compute the real rank after subtracting a common witness matrix."""
    rows = []
    for w in W[:-1]:
        d = sub(w, W[-1])
        rows.append([d[0][0].a, d[1][1].a]
                    + [coefficient for i, j in combinations(range(3), 2)
                       for coefficient in (d[i][j].a, d[i][j].b)])
    rank = 0
    for k in range(8):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][k]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        coeff = rows[rank][k]
        rows[rank] = [x/coeff for x in rows[rank]]
        for i in range(rank+1, len(rows)):
            factor = rows[i][k]
            rows[i] = [x-factor*y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def verify_weyl(data):
    require(isinstance(data["denominator"], int) and data["denominator"] > 0,
            "invalid encoding denominator")
    projectors, weights = rational_orbit(data["fiducial"])
    require(set(data["fits"]) == {"1/2", "1", "2", "adaptive"}, "incomplete certificate")
    intervals = {}
    for mode, c in data["fits"].items():
        lower, upper = F(c["lower"]), F(c["upper"])
        require(F(3, 4) < lower < upper <= 1, "invalid interval")
        verify_primal(projectors, weights, mode, c, data["denominator"], lower)
        W = verify_dual(projectors, weights, mode, c, data["denominator"], upper)
        rank = witness_affine_rank(W)
        require(rank == 8, "witness does not span eight directions")
        if mode == "1":
            mean = scale(sum_matrices(W), F(1, 9))
            centered = [sub(w, mean) for w in W]
            norm_squared = sum(trace_pair(w, w) for w in centered)
            overlap = sum(trace_pair(w, p) for w, p in zip(centered, projectors))
            # The centered projector tuple has squared Frobenius norm 6.
            residual_fraction = 1 - overlap**2/(6*norm_squared)
            require(F(9, 100)**2 < residual_fraction < F(19, 200)**2,
                    "unexpected witness departure from centered projectors")
        intervals[mode] = (str(lower), str(upper), rank)
    # For v_H = (1 + 4 cos(pi/9))/6, the cosine is the unique root of
    # 8x^3 - 6x - 1 = 0 above 1/2.
    separator = F(793, 1000)
    cosine_test = (6*separator - 1)/4
    require(cosine_test > F(1, 2) and 8*cosine_test**3 - 6*cosine_test - 1 < 0,
            "separator is not below the Hesse benchmark")
    require(F(intervals["1"][1]) < separator, "fixed candidate is not below Hesse")
    return intervals


if __name__ == "__main__":
    path = Path(__file__).with_name("exact_weyl.json.gz")
    with gzip.open(path, "rt", encoding="utf-8") as file:
        print(verify_weyl(json.load(file)))
