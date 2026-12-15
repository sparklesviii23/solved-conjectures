"""Exact policy-flow and comparison tests on small two-stage examples."""

from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import sqrt
from random import Random

rng = Random(881)
states = (0, 1)
actions = (0, 1)
candidates = range(3)
triples = range(6)


def prob():
    return F(rng.randrange(5), 4)


def distribution(n):
    w = [rng.randint(1, 5) for i in range(n)]
    return [F(x, sum(w)) for x in w]


def mass(p, i):
    return p if i else 1 - p


def test():
    prior = distribution(3)
    weights = distribution(6)
    initial = [rng.randrange(2) for i in triples]
    label = [i // 2 for i in triples]
    pi = {(c, h, s): prob() for c, h, s in product(candidates, states, states)}
    # Rows are laws of (reward, next state), with the last next state fixed.
    M = {}
    for i, h, s, a in product(triples, states, states, actions):
        row = distribution(2 if h else 4)
        M[i, h, s, a] = {
            (r, t): row[r if h else 2 * r + t]
            for r in states
            for t in (range(1) if h else states)
        }
    V = {(c, 2, 0): F(0) for c in candidates}
    for h in (1, 0):
        for c, s in product(candidates, states):
            V[c, h, s] = min(
                sum(
                    mass(pi[c, h, s], a) * w * (r + V[c, h + 1, t])
                    for a in actions
                    for (r, t), w in M[i, h, s, a].items()
                )
                for i in triples
                if label[i] == c
            )
    d = {(i, s): F(s == initial[i]) for i, s in product(triples, states)}
    simulated = d.copy()
    mu = {}
    simreward = actual = F(0)
    for h in states:
        old = d
        d = defaultdict(F)
        simnext = defaultdict(F)
        for s in states:
            reach = sum(weights[i] * old[i, s] for i in triples)
            assert reach == sum(weights[i] * simulated[i, s] for i in triples)
            mu[h, s] = (
                sum(weights[i] * simulated[i, s] * pi[label[i], h, s] for i in triples)
                / reach
                if reach
                else F(1, 2)
            )
            for a in actions:
                assert reach * mass(mu[h, s], a) == sum(
                    weights[i] * simulated[i, s] * mass(pi[label[i], h, s], a)
                    for i in triples
                )
                for r, t in M[0, h, s, a]:
                    q = (
                        sum(
                            weights[i] * old[i, s] * M[i, h, s, a][r, t]
                            for i in triples
                        )
                        / reach
                        if reach
                        else M[0, h, s, a][r, t]
                    )
                    for i in triples:
                        dx = old[i, s] * mass(mu[h, s], a) * M[i, h, s, a][r, t]
                        dy = simulated[i, s] * mass(pi[label[i], h, s], a) * q
                        d[i, t] += dx
                        simnext[i, t] += dy
                        actual += r * weights[i] * dx
                        simreward += r * weights[i] * dy
        simulated = simnext
    assert actual == simreward
    joint = defaultdict(lambda: [F(0)] * 6)
    for i in triples:
        s = initial[i]
        for a, b in product(actions, repeat=2):
            for (r, t), x in M[i, 0, s, a].items():
                for (u, _), y in M[i, 1, t, b].items():
                    joint[s, a, r, t, b, u][i] += (
                        weights[i] * x * y * mass(mu[0, s], a) * mass(mu[1, t], b)
                    )
    assert sum(sum(row) for row in joint.values()) == 1
    perf = [
        sum((z[2] + z[5]) * row[i] for z, row in joint.items()) / weights[i]
        for i in triples
    ]
    assert sum(weights[i] * perf[i] for i in triples) == actual
    gaps = [V[label[i], 0, initial[i]] - perf[i] for i in triples]
    H, m, K = 2, 8, 4
    B = 4 * m + 4
    eta = 1 / (H * B * sqrt(K))
    beta = (H * eta) ** 2 / 2
    D = pay = 0.0
    for row in joint.values():
        pz = sum(row)
        if not pz:
            continue
        post = [sum(row[i] for i in triples if label[i] == c) / pz for c in candidates]
        aff = sum(sqrt(p * q) for p, q in zip(prior, post))
        D += 2 * float(pz) * (1 - aff)
        update = [beta + (1 - beta) * sqrt(q / p) / aff for p, q in zip(prior, post)]
        assert abs(sum(p * u for p, u in zip(prior, update)) - 1) < 1e-12
        pay += sum(
            row[i] * (1 + eta * float(gaps[i]) + 2 * (eta * H) ** 2) / update[label[i]]
            for i in triples
        )
    assert (
        sum(g * w for g, w in zip(gaps, weights)) <= 4 * H * m * sqrt(max(0, D)) + 1e-10
    )
    assert pay <= 1 + B**2 * (H * eta) ** 2 + 1e-10


if __name__ == "__main__":
    for _ in range(100):
        test()
    print("100 six-triple games passed.")
    print(
        "Exact rational tests: occupancy matching, expected rewards, trajectory masses."
    )
    print(
        "Floating point tests: Hellinger comparison and smoothed update, tolerance 1e-10."
    )
