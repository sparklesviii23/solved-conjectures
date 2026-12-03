"""Check exact irreducibility, extremality and basis partitions used in Structured-d4.md."""

from fractions import Fraction as F
from itertools import combinations, permutations, product
import json
from pathlib import Path

# Allow `python3 -IS /absolute/path/verify_structure.py` without external dependencies.
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rational_frame import ONE, ZERO, add, conj, dot, frame_effects


def rank_mod_prime(rows, prime):
    rows = [[(v.numerator * pow(v.denominator, -1, prime)) % prime for v in row] for row in rows]
    rank = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inverse = pow(rows[rank][j], -1, prime)
        for i in range(rank + 1, len(rows)):
            scale = rows[i][j] * inverse
            rows[i] = [(a - scale * b) % prime for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def verify_surrogate(path, *, record=None):
    obj = json.loads(path.read_text()) if record is None else record
    e, columns = frame_effects(obj['chart'], obj['chart_denominator'])
    assert len(e) == len(obj['effects'])
    for a, effect in enumerate(e):
        for i in range(4):
            for j in range(4):
                assert effect[i][j] == tuple(F(v) for v in obj['effects'][a][i][j])
    for i in range(4):
        for j in range(4):
            total = ZERO
            for effect in e:
                total = add(total, effect[i][j])
            assert total == (ONE if i == j else ZERO)
    assert all(any(v != ZERO for v in column) for column in columns)
    reached = {0}
    for _ in range(len(columns)):
        reached.update(a for a, ray in enumerate(columns)
                       if any(dot(list(map(conj, columns[b])), ray) != ZERO for b in list(reached)))
    assert len(reached) == len(e)
    coordinates = [[effect[i][i][0] for i in range(4)]
                   + [c for i, j in combinations(range(4), 2) for c in effect[i][j]] for effect in e]
    # A nonzero minor modulo a prime certifies a nonzero Gaussian-rational-frame minor over Q.
    assert rank_mod_prime(coordinates, 1_000_003) == len(e)
    trace = [sum(abs(z[0])**2 + abs(z[1])**2 for z in ray) for ray in columns]
    if len(e) > 10:
        minimum = min(trace)
        gap = F(1, 10_000)
        assert gap < minimum
        for i, j in combinations(range(len(e)), 2):
            re, im = dot(list(map(conj, columns[i])), columns[j])
            normalized_overlap = (re**2 + im**2)/(trace[i]*trace[j])
            assert 2*(1-normalized_overlap) > (6*gap/minimum)**2
    if len(e) == 10 and obj.get('family') == 'flag-hesse':
        bridge_distance = (1-max(trace))/2
        assert bridge_distance > 0
        certified_distance = F(bridge_distance*10**12//1, 10**12)
        print(f'Distance from any unsplit flagged Hesse is at least {certified_distance}')
    print(f'{path.name}: exact rank-one Parseval POVM, connected overlap graph, {len(e)} independent effects')


Z5 = (F(0), F(0))
U5 = (F(1), F(0))


def times5(x, y):
    return x[0]*y[0] + 5*x[1]*y[1], x[0]*y[1] + x[1]*y[0]


def real_dot(x, y):
    total = Z5
    for a, b in zip(x, y):
        total = add(total, times5(a, b))
    return total


def integer_rays():
    coordinate = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    pairings = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]
    d4 = [tuple(a + s*b for a, b in zip(coordinate[i], coordinate[j]))
          for matching in pairings for i, j in matching for s in (1, -1)]
    cube = [(1, *s) for parity in (1, -1) for s in product((1, -1), repeat=3)
            if s[0]*s[1]*s[2] == parity]
    return [[tuple((F(v), F(0)) for v in ray) for ray in family] for family in (d4, coordinate + cube)]


def golden_rays():
    # Vertices up to sign, in Q(sqrt(5)). First nonzero coordinate is positive.
    seed = [Z5, (F(1, 2), F(0)), (F(1, 4), F(1, 4)), (F(-1, 4), F(1, 4))]
    rays = []
    for p in permutations(range(4)):
        if sum(i > j for i, j in combinations(p, 2)) % 2:
            continue
        ray = [seed[k] for k in p]
        nonzero = [i for i, c in enumerate(ray) if c != Z5]
        for s, t in product((1, -1), repeat=2):
            copy = ray[:]
            i, j = nonzero[1:]
            copy[i] = (s * ray[i][0], s * ray[i][1])
            copy[j] = (t * ray[j][0], t * ray[j][1])
            rays.append(tuple(copy))
    selected = [0, 13, 34, 45, 1, 15, 32, 46, 2, 12, 33, 47]
    assert len(rays) == len(set(rays)) == 48
    return [rays[i] for i in selected]


def check_bases_and_graph(name, rays):
    assert len(rays) == len(set(rays)) == 12
    for start in (0, 4, 8):
        for i, j in combinations(range(start, start + 4), 2):
            assert real_dot(rays[i], rays[j]) == Z5
        assert all(real_dot(rays[i], rays[i]) != Z5 for i in range(start, start + 4))
    reached = {0}
    for _ in range(len(rays)):
        old = set(reached)
        reached.update(i for i, ray in enumerate(rays)
                       if any(real_dot(ray, rays[j]) != Z5 for j in old))
    assert len(reached) == len(rays)
    print(f'{name}: exact three orthogonal four-ray groups and connected untwisted overlap graph')


def verify_small_coupling():
    base = F('.78558')
    claimed = F('.785')
    # Multiplication on the left by two Givens rotations, each at t=10^-6,
    # changes the row frame by at most 4t in operator norm. A rank-one outer
    # product changes by at most twice the row displacement.
    t = F(1, 10**6)
    radius = 8*t
    min_trace = F(1, 2)
    assert (8*claimed - 1)*radius < (1 - claimed/base)*min_trace/4
    assert claimed > F('.782330023')
    print('Tetrahedral Cayley row-Givens bridges: exact residual margin at visibility .785')


def main():
    folder = Path(__file__).resolve().parent
    paths = [Path(v) for v in sys.argv[1:]] or [folder / 'split-hesse-frame.json']
    for path in paths:
        verify_surrogate(path)
    d4, cube = integer_rays()
    check_bases_and_graph('24-cell / D4', d4)
    check_bases_and_graph('16-cell + 8-cell', cube)
    check_bases_and_graph('600-cell subset', golden_rays())
    verify_small_coupling()


if __name__ == '__main__':
    main()
