"""Numerical fast fail for the dimension-three Horn relaxation on Hesse."""
from collections import defaultdict
from itertools import combinations, product

import numpy as np
from scipy.optimize import linprog


def horn_indices():
    for size in (1, 2):
        subsets = list(combinations(range(3), size))
        for left, right, result in product(subsets, repeat=3):
            if sum(left) + sum(right) != sum(result) + size * (size - 1) // 2:
                continue
            if size == 2 and left[0] + right[0] > result[0]:
                continue
            yield left, right, result


def horn_program(costs, extended=False):
    known = {
        **{f"T{i}": np.linalg.eigvalsh(costs[i])[::-1] for i in range(3)},
        **{f"D{i}{j}": np.linalg.eigvalsh(costs[i] - costs[j])[::-1]
           for i, j in combinations(range(3), 2)},
        "S": np.linalg.eigvalsh(sum(costs))[::-1],
    }
    names = ("X", "U", "M0", "M1", "M2", "B01", "B02", "B12")
    basis = np.eye(3 * len(names))
    profiles = {name: basis[index*3:index*3+3] for index, name in enumerate(names)}
    profiles |= {name: np.zeros((3, len(basis))) for name in known}
    constants = {name: known.get(name, np.zeros(3)) for name in profiles}
    profiles["3X"] = profiles["X"] * 3
    constants["3X"] = np.zeros(3)
    constraints = []
    rhs = []

    def expression(name):
        if name.startswith("-"):
            return -profiles[name[1:]][::-1], -constants[name[1:]][::-1]
        return profiles[name], constants[name]

    def add(row, right):
        constraints.append(row)
        rhs.append(right)

    def add_horn(a, b, c):
        pa, ka = expression(a)
        pb, kb = expression(b)
        pc, kc = expression(c)
        for i, j, k in horn_indices():
            add(pc[list(k)].sum(axis=0) - pa[list(i)].sum(axis=0) - pb[list(j)].sum(axis=0),
                ka[list(i)].sum() + kb[list(j)].sum() - kc[list(k)].sum())

    for name in names:
        for index in range(2):
            add(profiles[name][index + 1] - profiles[name][index], 0)
    for i, j in combinations(range(3), 2):
        add_horn(f"M{j}", f"-M{i}", f"D{i}{j}")
        k = 3 - i - j
        add_horn(f"M{i}", f"M{j}", f"B{i}{j}")
        add_horn(f"B{i}{j}", f"M{k}", "U")
    add_horn("U", "S", "3X")
    if extended:
        for i in range(3):
            add_horn(f"M{i}", f"T{i}", "X")
    objective = sum(profiles[f"M{i}"][0] for i in range(3))
    equalities = np.array([profiles[name].sum(axis=0) for name in names])
    result = linprog(objective, A_ub=constraints, b_ub=rhs, A_eq=equalities,
                     b_eq=np.zeros(len(names)), bounds=[(None, None)] * len(basis))
    if not result.success:
        raise RuntimeError(result.message)
    return result.fun


if __name__ == "__main__":
    base = [(0, 1, -np.exp(2j * np.pi * k / 3)) for k in range(3)]
    rays = np.array(base + [(b, c, a) for a, b, c in base]
                    + [(c, a, b) for a, b, c in base]) / np.sqrt(2)
    costs = [(np.eye(3) / 3 - np.outer(ray, ray.conj())) / 2 for ray in rays]
    values = defaultdict(list)
    for indices in combinations(range(9), 3):
        independent = abs(np.linalg.det(rays[list(indices)])) > 1e-8
        for extended in (False, True):
            values[extended, independent].append(
                horn_program([costs[i] for i in indices], extended)
            )
    for (extended, independent), results in sorted(values.items()):
        print(f"extended={extended} independent={independent} n={len(results)} "
              f"min={min(results):.15f} max={max(results):.15f}")
