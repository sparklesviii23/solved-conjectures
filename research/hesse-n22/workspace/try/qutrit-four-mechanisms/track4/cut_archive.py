"""Standalone exact replay for the weighted obstruction and determinant-swap bound."""

from fractions import Fraction as F
from itertools import combinations, permutations
from math import isqrt, prod
from pathlib import Path
from zipfile import ZipFile
import gzip
import json
import sys

LABELS = tuple(range(9))
AXES = tuple(range(3))
TRIPLES = tuple(combinations(LABELS, 3))
TRIPLE_INDEX = {triple: index for index, triple in enumerate(TRIPLES)}
ASSIGNMENTS = tuple(permutations(AXES))
ZERO = (0, 0)
ONE = (1, 0)
I3 = tuple(tuple(ONE if i == j else ZERO for j in AXES) for i in AXES)
PARTITIONS = tuple(
    (first, second, tuple(i for i in left if i not in second))
    for first in TRIPLES if first[0] == 0
    for left in [tuple(i for i in LABELS if i not in first)]
    for second in combinations(left, 3) if second[0] == left[0]
)


def add(a, b):
    return a[0] + b[0], a[1] + b[1]


def scale(c, a):
    return c * a[0], c * a[1]


def multiply(a, b):
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def conj(a):
    return a[0], -a[1]


def total(values):
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


def dot(a, b):
    return total(multiply(conj(x), y) for x, y in zip(a, b))


def norm2(a):
    return sum(x*x + y*y for x, y in a)


def projector(ray):
    inverse_norm = F(1, norm2(ray))
    return tuple(tuple(scale(inverse_norm, multiply(a, conj(b))) for b in ray) for a in ray)


def trace(matrix):
    return sum(matrix[i][i][0] for i in AXES)


def trace_product(a, b):
    result = total(multiply(a[i][j], b[j][i]) for i in AXES for j in AXES)
    assert result[1] == 0
    return result[0]


def matrix_sum(matrices, coefficients):
    return tuple(tuple(total(scale(c, a[i][j]) for a, c in zip(matrices, coefficients))
                       for j in AXES) for i in AXES)


def identity_weights(projectors):
    def coordinates(matrix):
        return ([matrix[i][i][0] for i in AXES]
                + [value for i, j in combinations(AXES, 2) for value in matrix[i][j]])

    rows = [list(row) for row in zip(*(coordinates(a) for a in (*projectors, I3)))]
    for column in LABELS:
        pivot = next(i for i in range(column, 9) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        denominator = rows[column][column]
        rows[column] = [x / denominator for x in rows[column]]
        for i in LABELS:
            if i != column:
                coefficient = rows[i][column]
                rows[i] = [x - coefficient*y for x, y in zip(rows[i], rows[column])]
    weights = tuple(row[-1] for row in rows)
    assert all(F(0) < c <= F(1) for c in weights)
    assert sum(weights) == 3 and matrix_sum(projectors, weights) == I3
    return weights


def determinants(rays):
    norms = tuple(map(norm2, rays))
    values = []
    for triple in TRIPLES:
        x, y, z = (rays[i] for i in triple)
        determinant = total(
            scale(sign, multiply(multiply(x[i], y[j]), z[k]))
            for sign, options in ((1, ((0, 1, 2), (1, 2, 0), (2, 0, 1))),
                                  (-1, ((2, 1, 0), (1, 0, 2), (0, 2, 1))))
            for i, j, k in options
        )
        values.append(F(norm2([determinant]), prod(norms[i] for i in triple)))
    return tuple(values)


def partition_data(determinants):
    probabilities = [F(0)] * len(TRIPLES)
    normalization = F(0)
    for partition in PARTITIONS:
        indices = tuple(TRIPLE_INDEX[t] for t in partition)
        weight = prod(determinants[i] for i in indices)
        normalization += weight
        for index in indices:
            probabilities[index] += weight
    return normalization, probabilities


def check_normalization(determinants, weights):
    z, unnormalized = partition_data(determinants)
    weighted_det = tuple(value * prod(weights[i] for i in triple)
                         for triple, value in zip(TRIPLES, determinants))
    weighted_z, weighted_marginals = partition_data(weighted_det)
    factor = prod(weights)
    assert weighted_z == factor*z
    assert weighted_marginals == [factor*value for value in unnormalized]
    assert all(sum(m for triple, m in zip(TRIPLES, unnormalized) if i in triple) == z
               for i in LABELS)
    return z, unnormalized


def verify_trace_obstruction(projectors, weights):
    shifts = tuple(3*c-1 for c in weights)
    assert sum(shifts) == 0 and sum(a*a for a in shifts) > 0
    assert sum(a*3*c for a, c in zip(shifts, weights)) == sum(a*a for a in shifts)
    frame_sum = matrix_sum(projectors, [1]*9)
    witness = matrix_sum((frame_sum, I3), (1, -3))
    assert trace(witness) == 0
    score = trace_product(witness, frame_sum)
    if frame_sum != matrix_sum((I3,), (3,)):
        assert score == trace_product(witness, witness) > 0
    return score


def verify_extreme():
    rays = (
        ((1, 0), ZERO, ZERO), ((10, 0), (1, 0), ZERO),
        ((10, 0), (-1, 0), ZERO), ((10, 0), ZERO, (1, 0)),
        ((10, 0), ZERO, (-1, 0)), ((20, 0), (1, 0), ZERO),
        ((20, 0), (-1, 0), ZERO), (ZERO, ONE, ZERO), (ZERO, ZERO, ONE),
    )
    rare = F(1, 10000)
    b = (1-rare)/6
    weights = (rare,) + (b*F(101, 100),)*4 + (b*F(401, 400),)*2 + (1-b/40, 1-b/50)
    p = tuple(map(projector, rays))
    assert all(0 < c < 1 for c in weights) and len(set(p)) == 9
    assert matrix_sum(p, weights) == I3
    assert verify_trace_obstruction(p, weights) > 0
    z, _ = check_normalization(determinants(rays), weights)
    assert z > 0
    for ray in rays[:7]:
        # The norm of a difference of rank-one projectors is the sine of the angle.
        assert F(norm2(ray[1:]), norm2(ray)) <= F(1, 100)
    coefficients = [F(1)]*7 + [F(1, 100)]*2
    allowance = 2*sum(coefficients)/12
    cluster_cost_lower = 7 - 3 - 7*F(1, 10)
    allowance_gap = allowance - cluster_cost_lower
    assert allowance_gap == -F(213, 100)
    weighted_trace = 2*sum(c*a for c, a in zip(weights, coefficients))
    assert 0 < weighted_trace < 3 and (3/weighted_trace)*allowance_gap <= allowance_gap

    duplicate_rays = (rays[0],)*7 + rays[7:]
    duplicate_weights = (F(1, 7),)*7 + (F(1), F(1))
    assert matrix_sum(tuple(map(projector, duplicate_rays)), duplicate_weights) == I3
    z_zero, _ = check_normalization(determinants(duplicate_rays), duplicate_weights)
    assert z_zero == 0

    # Distinct rays, all contact weights strictly below one, still with Z=0.
    planar_rays = tuple(((1, 0), (k, 0), ZERO) for k in (-3, -2, -1, 0, 1, 2, 3))
    planar_rays += ((ONE, ZERO, (3, 0)), (ONE, ZERO, (-3, 0)))
    raw = (F(11, 360), F(1, 30), F(11, 120), F(26, 45),
           F(11, 120), F(1, 30), F(11, 360), F(1, 18), F(1, 18))
    distinct_weights = tuple(f*norm2(ray) for f, ray in zip(raw, planar_rays))
    assert all(0 < c < 1 for c in distinct_weights)
    assert matrix_sum(tuple(map(projector, planar_rays)), distinct_weights) == I3
    assert check_normalization(determinants(planar_rays), distinct_weights)[0] == 0
    print("Unequal rare-label example: exact signed dual support <= -213/100. Zero-Z examples checked")


def swap(partition, first, second, i, j):
    exchanged = list(partition)
    exchanged[first] = tuple(sorted((set(partition[first]) - {i}) | {j}))
    exchanged[second] = tuple(sorted((set(partition[second]) - {j}) | {i}))
    return tuple(sorted(exchanged))


def cutting_type(partition, selected):
    return tuple(sorted((len(set(t) & selected) for t in partition), reverse=True))


def verify_cut_bound():
    assert len(PARTITIONS) == len(set(PARTITIONS)) == 280
    assert len(TRIPLES) == 84
    # Invert every possible swap in each of the four comparison arguments.
    # Rows of A_ij(A^-1)_ji sum to one, so r full rows carry at least r/3 times original weight.
    comparisons = (
        (2, (2, 0, 0), (1, 1, 0), 2, F(4, 3), 4),
        (3, (3, 0, 0), (2, 1, 0), 3, F(2), 1),
        (3, (2, 1, 0), (1, 1, 1), 2, F(2, 3), 12),
        (4, (3, 1, 0), (2, 1, 1), 3, F(1), 2),
    )
    for size, origin, target, active, mass_ratio, maximum_inverse in comparisons:
        selected = set(range(size))
        inverse_count = {}
        for partition in PARTITIONS:
            if cutting_type(partition, selected) != origin:
                continue
            row_count = 0
            for first, block in enumerate(partition):
                chosen = set(block) & selected
                if len(chosen) != active:
                    continue
                for second, outside in enumerate(partition):
                    if set(outside) & selected:
                        continue
                    row_count += len(chosen)
                    for i in chosen:
                        for j in outside:
                            new = swap(partition, first, second, i, j)
                            assert cutting_type(new, selected) == target
                            inverse_count[new] = inverse_count.get(new, 0) + 1
            assert F(row_count, 3) == mass_ratio
        assert max(inverse_count.values()) == maximum_inverse

    # Validate coefficientwise consequences for an arbitrary nonnegative mass vector.
    cuts = {1: F(2), 2: F(5, 2), 3: F(39, 14), 4: F(10, 3)}
    for size in cuts:
        selected = set(range(size))
        for partition in PARTITIONS:
            kind = cutting_type(partition, selected)
            count = sum(n*(3-n) for n in kind)
            # Weighted multiples of the type inequalities are subtracted from cost minus cut.
            multipliers = {
                1: (),
                2: ((F(3, 2), (1, 1, 0), (2, 0, 0), F(1, 3)),),
                3: ((F(39, 28), (2, 1, 0), (3, 0, 0), F(2)),
                    (F(45, 14), (1, 1, 1), (2, 1, 0), F(1, 18))),
                4: ((F(8, 3), (2, 1, 1), (3, 1, 0), F(1, 2)),),
            }
            remainder = count-cuts[size]
            for coefficient, high, low, ratio in multipliers[size]:
                remainder -= coefficient*((kind == high) - ratio*(kind == low))
            assert remainder >= 0
    kappa = min(cut / (size*(9-size)) for size, cut in cuts.items())
    assert kappa == F(13, 84)
    visibility_squared = 3*(3*kappa/4)**2
    assert visibility_squared == F(507, 12544) > F(1, 25)
    # Independent rational arithmetic for the equal-weight Gurvits constant.
    assert F(3**9, 6)*F(1, 2)*F(4, 9)**7 == F(4096, 729)
    print("Determinant swap/combinatorial constants: universal equal-weight lower bound 13 sqrt(3)/112 > 1/5")


def projected_factor(projector_matrix, factor):
    factor = tuple(tuple(factor[3*i+j] for j in AXES) for i in AXES)
    perpendicular = matrix_sum((I3, projector_matrix), (1, -1))
    columns = tuple(tuple(total(multiply(perpendicular[i][k], factor[k][j]) for k in AXES)
                          for i in AXES) for j in AXES)
    cost = tuple(tuple(total(multiply(column[i], conj(column[j])) for column in columns)
                       for j in AXES) for i in AXES)
    assert trace_product(projector_matrix, cost) == 0 and trace(cost) > 0
    return cost


def axes_cost(triple, diagonals):
    return min(sum(diagonals[label][axis] for label, axis in zip(triple, assignment))
               for assignment in ASSIGNMENTS)


def labeled_basis(ray0, ray1):
    count = norm2(ray0)
    if not count:
        return None
    coefficient = dot(ray0, ray1)
    second = tuple(add(scale(count, x), scale(-1, multiply(coefficient, y)))
                   for x, y in zip(ray1, ray0))
    if not norm2(second):
        return None
    third = tuple(conj(add(multiply(ray0[j], second[k]), scale(-1, multiply(ray0[k], second[j]))))
                  for j, k in ((1, 2), (2, 0), (0, 1)))
    assert all(dot(a, b) == ZERO for a, b in combinations((ray0, second, third), 2))
    return tuple(map(projector, (ray0, second, third)))


def basis_cost(triple, costs, basis):
    projections = [[trace_product(costs[label], q) for q in basis] for label in triple]
    return min(sum(projections[i][axis] for i, axis in enumerate(assignment))
               for assignment in ASSIGNMENTS)


def signed_score(z, masses, scores, allowance):
    return allowance - sum(m*cost for m, cost in zip(masses, scores))/z


def archived_fixture(data, use_contact_bases=True):
    rays = tuple(tuple(tuple(z) for z in ray) for ray in data["rays"])
    projectors = tuple(map(projector, rays))
    weights = identity_weights(projectors)
    witness = verify_trace_obstruction(projectors, weights)
    assert witness > 0
    dets = determinants(rays)
    if use_contact_bases:
        z, masses = check_normalization(dets, weights)
    else:
        z, masses = partition_data(dets)
    assert z > 0
    costs = tuple(projected_factor(p, a) for p, a in zip(projectors, data["factors"]))
    normalizer = sum(c*trace(a) for c, a in zip(weights, costs))/3
    assert normalizer > 0
    allowance = sum(map(trace, costs))/12
    diagonals = tuple(tuple(a[i][i][0] for i in AXES) for a in costs)
    best_costs = [axes_cost(t, diagonals) for t in TRIPLES]
    for t_index, triple in enumerate(TRIPLES):
        if masses[t_index] == 0:
            continue
        proposal = data["polar"][t_index]
        basis = labeled_basis(tuple(tuple(proposal[3*i]) for i in AXES),
                              tuple(tuple(proposal[3*i+1]) for i in AXES))
        if basis is not None:
            best_costs[t_index] = min(best_costs[t_index], basis_cost(triple, costs, basis))
        if use_contact_bases:
            for i, j in permutations(triple, 2):
                basis = labeled_basis(rays[i], rays[j])
                if basis is not None:
                    best_costs[t_index] = min(best_costs[t_index], basis_cost(triple, costs, basis))
    return signed_score(z, masses, best_costs, allowance)/normalizer


def sqrt_interval(value):
    grid = 10**24
    base = isqrt(value.numerator * grid**2 // value.denominator)
    return F(base, grid), F(base+1, grid)


def upper_product(coefficient, bounds):
    return max(coefficient*bounds[0], coefficient*bounds[1])


def shared_tuple_score(proposals, adaptive=False):
    flux = tuple(F(k, 100) for k in (48, 35, 63))
    plane = tuple((flux[(g+1)%3], 1-flux[(g+2)%3]) for g in AXES)
    weights = tuple(sum(plane[i//3])/3 for i in LABELS)
    assert weights[::3] == (F(6, 25), F(23, 60), F(113, 300))
    # Each phase triple kills its off-diagonal entries; the surviving diagonal
    # contributions are flux[j]+(1-flux[j]) for coordinate j.
    assert all(plane[(axis-1)%3][0]+plane[(axis-2)%3][1] == 1 for axis in AXES)
    mass = tuple(tuple(t/sum(pair) for t in pair) for pair in plane)
    unweighted_diagonal = tuple(3*(mass[(axis-1)%3][0]+mass[(axis-2)%3][1]) for axis in AXES)
    assert any(x != 3 for x in unweighted_diagonal)
    separation = sum((x-3)**2 for x in unweighted_diagonal)
    assert separation > 0

    small = F(63, 100)
    rest = (3-small*weights[0])/(3-weights[0])
    traces = (small,) + (rest,)*8
    eps = tuple(F(k, 100) for k in (48, 50, 49) for _ in range(3))
    assert sum(c*s for c, s in zip(weights, traces)) == 3
    diagonals = []
    for i, (s, e) in enumerate(zip(traces, eps)):
        g = i//3
        a, b = mass[g]
        diagonal = [F(0)]*3
        diagonal[g], diagonal[(g+1)%3], diagonal[(g+2)%3] = s*(1-e), s*e*b, s*e*a
        diagonals.append(diagonal)

    off_diagonal_roots = tuple(
        tuple(sqrt_interval(k*prod(pair)) for k in (1, 3)) for pair in mass
    )

    def upper_cost(label, q):
        g, phase = divmod(label, 3)
        real, imag = q[(g+1)%3][(g+2)%3]
        s, e = traces[label], eps[label]
        root, root3 = off_diagonal_roots[g]
        return (sum(diagonals[label][i]*q[i][i][0] for i in AXES)
                + upper_product(s*e*(-2 if phase == 0 else 1)*real, root)
                + upper_product(s*e*(0, 1, -1)[phase]*imag, root3))

    radial = tuple(prod(p[i] for p in mass) for i in (0, 1))
    root_lo, root_hi = sqrt_interval(prod(radial))
    det_bounds = []
    for triple in TRIPLES:
        groups = [i//3 for i in triple]
        if len(set(groups)) == 1:
            det_bounds.append((F(0), F(0)))
        elif len(set(groups)) == 2:
            shared = next(g for g in groups if groups.count(g) == 2)
            other = next(g for g in groups if groups.count(g) == 1)
            occupied = (shared-other)%3 - 1
            det = 3*prod(mass[shared])*mass[other][occupied]
            det_bounds.append((det, det))
        else:
            cos_double = 2 if sum(i%3 for i in triple)%3 == 0 else -1
            lo = sum(radial)+min(cos_double*root_lo, cos_double*root_hi)
            hi = sum(radial)+max(cos_double*root_lo, cos_double*root_hi)
            assert lo >= 0
            det_bounds.append((lo, hi))

    zlo, _ = partition_data(tuple(d[0] for d in det_bounds))
    _, weighted_masses_hi = partition_data(tuple(d[1] for d in det_bounds))
    assert zlo > 0
    costs = []
    for triple, proposal in zip(TRIPLES, proposals, strict=True):
        bound = axes_cost(triple, diagonals)
        basis = labeled_basis(tuple(tuple(proposal[3*i]) for i in AXES),
                              tuple(tuple(proposal[3*i+1]) for i in AXES))
        if basis is not None:
            projections = tuple(tuple(upper_cost(label, q) for q in basis) for label in triple)
            bound = min(bound, min(sum(projections[i][axis] for i, axis in enumerate(assignment))
                                   for assignment in ASSIGNMENTS))
        assert bound >= 0
        costs.append(bound)
    if adaptive:
        cost,part = min((sum(costs[TRIPLE_INDEX[t]] for t in part),part) for part in PARTITIONS)
        return 1-3*cost/sum(traces),part
    score = signed_score(zlo, weighted_masses_hi, costs, sum(traces)/12)
    return score


def load_data():
    filename = "weighted_data.json.gz"
    if Path(sys.argv[0]).suffix == ".pyz":
        with ZipFile(sys.argv[0]) as archive:
            return json.loads(gzip.decompress(archive.read("weighted/"+filename)))
    return json.loads(gzip.decompress(Path(__file__).with_name(filename).read_bytes()))


def verify():
    verify_cut_bound()
    verify_extreme()
    data = load_data()
    score = shared_tuple_score(data["shared_proposals"])
    assert score >= F(1156, 10000)
    print(f"Shared m=63/100: exact trace obstruction, signed dual lower bound {score*10000//1}/10000")
    for name, fixture in data["fixtures"].items():
        score = archived_fixture(fixture)
        assert score > 0
        print(f"Archived {name}: exact trace obstruction, signed dual lower bound {score*10000//1}/10000")
    named = {name: archived_fixture(entry["physical"], use_contact_bases=False)
             for name, entry in data["named"].items()}
    assert len(named) == 11
    named_minimum = min(named.values())
    assert named_minimum >= F(733, 10000)
    print(f"11 rationalized named selections: worst signed dual lower bound {named_minimum*10000//1}/10000")
    counts = {}
    scores = {}
    for name, rows in data["scores"].items():
        assert all("frame" not in row and "cost" not in row for row in rows)
        positives = {str(row["trial"]) for row in rows if F(row["b1"]) > 0}
        counts[name] = len(positives)
        if positives:
            recovered = data["recovered"][name]
            assert set(recovered) == positives
            scores.update({(name, int(trial)): archived_fixture(fixture, use_contact_bases=False)
                           for trial, fixture in recovered.items()})
    assert counts["polar"] == 303 and counts["full"] == 8
    assert sum(counts.values()) == 311 and sum(map(len, data["scores"].values())) == 8266
    assert len(scores) == 311
    worst = min(scores, key=scores.__getitem__)
    worst_bound = scores[worst]
    assert worst_bound >= F(1489, 10000)
    print(f"311 recovered polar failures: exact trace obstruction on each frozen tuple, "
          f"worst signed dual lower bound {worst_bound*10000//1}/10000 ({worst[0]} trial {worst[1]})")


if __name__ == "__main__":
    verify()
