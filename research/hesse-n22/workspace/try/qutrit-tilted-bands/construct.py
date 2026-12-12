"""Exact construction with optional floating-point acceleration."""

from mixture import *
from itertools import product, count


def recover(E, d, atoms):
    cols = [vector(labels, basis(x, y, d), len(E)) for labels, x, y in atoms]
    b = sum(target(E)[:-1], []) + [1]
    w = solve(cols, b)
    if w is None:
        return
    rows = [[str(p), *atom] for p, atom in zip(w, atoms)]
    verify(E, d, rows)
    return rows


def phase_one(columns, target_column):
    """Exact phase I with nonnegative artificial variables and Bland pivots."""
    n, m = len(columns), len(target_column)
    rows = []
    for i, val in enumerate(target_column):
        sign = 1 if val >= 0 else -1
        rows.append(
            [F(sign * c[i]) for c in columns]
            + [F(i == j) for j in range(m)]
            + [abs(F(val))]
        )
    basic = list(range(n, n + m))
    while True:
        artificial = [row for i, row in zip(basic, rows) if i >= n]
        if all(row[-1] == 0 for row in artificial):
            return {i: row[-1] for i, row in zip(basic, rows) if i < n and row[-1] > 0}
        j = next(
            (
                k
                for k in range(n + m)
                if sum(row[k] for row in artificial) > int(k >= n)
            ),
            None,
        )
        if j is None:
            return
        _, _, i = min(
            (row[-1] / row[j], basic[t], t) for t, row in enumerate(rows) if row[j] > 0
        )
        rows[i] = [a / rows[i][j] for a in rows[i]]
        basic[i] = j
        for t, row in enumerate(rows):
            if t != i and row[j]:
                rows[t] = [a - row[j] * b for a, b in zip(row, rows[i])]


def rays(d):
    # Span the Hermitian space early, then enumerate the entire lattice.
    e = [[(int(i == j), 0) for i in range(3)] for j in range(3)]
    yield e[0], e[1]
    for i, j in PAIRS:
        for t in ((1, 0), (0, 1)):
            x = e[i].copy()
            x[j] = t
            yield x, e[j]
    vectors = list(e)
    for radius in count(1):
        for t in product(range(-radius, radius + 1), repeat=6):
            if max(map(abs, t)) != radius:
                continue
            y = list(zip(t[::2], t[1::2]))
            for x in vectors:
                try:
                    basis(x, y, d)
                except ValueError:
                    continue
                yield x, y
            vectors.append(y)


def exhaustive(E, d):
    # Use every label assignment on growing finite sets of enumerated bases.
    labels = [i for i, M in enumerate(E) if any(M)]
    if not labels:
        raise ValueError("empty POVM")
    pool = []
    cols = []
    for j, (x, y) in enumerate(rays(d), 1):
        B = basis(x, y, d)
        for L in product(labels, repeat=3):
            pool.append((L, x, y))
            cols.append(vector(L, B, len(E)))
        if j == 7 or j & (j - 1) == 0:
            w = phase_one(cols, sum(target(E)[:-1], []) + [1])
            if w:
                result = [[str(value), *pool[i]] for i, value in w.items()]
                verify(E, d, result)
                return result


def propose(E, d, seed=128):
    import numpy as np
    from scipy.optimize import linprog

    rng = np.random.default_rng(seed)
    n = len(E)
    rays = []
    for row in E:
        M = np.diag(np.array(row[:3], complex))
        for k, (i, j) in enumerate(PAIRS):
            M[i, j] = float(row[3 + 2 * k]) + 1j * np.sqrt(d) * float(row[4 + 2 * k])
            M[j, i] = M[i, j].conjugate()
        rays.append(np.linalg.eigh(M)[1][:, -1])
    atoms = []
    cols = []
    for step in range(6):
        for labels in combinations(range(n), 3):
            a = np.stack([rays[j] for j in labels], axis=1)
            if step:
                a += 0.055 * (rng.normal(size=a.shape) + 1j * rng.normal(size=a.shape))
            u, _, v = np.linalg.svd(a)

            def lattice(col):
                return [
                    [round(100 * z.real), round(100 * z.imag / np.sqrt(d))] for z in col
                ]

            x, y = map(lattice, (u @ v).T[:2])
            B = basis(x, y, d)
            atoms.append((labels, x, y))
            cols.append(vector(labels, B, n))
        rhs = np.array(sum(target(E)[:-1], []) + [1], float)
        res = linprog(
            rng.random(len(cols)),
            A_eq=np.array(cols, float).T,
            b_eq=rhs,
            method="highs-ds",
        )
        if res.success:
            ans = recover(E, d, [atom for atom, w in zip(atoms, res.x) if w > 1e-10])
            if ans:
                return ans


def construct(E, d=1, accelerate=True):
    if accelerate and len(E) >= 3:
        try:
            ans = propose(E, d)
        except (ImportError, ArithmeticError, ValueError, RuntimeError):
            ans = None
        if ans:
            return ans
    return exhaustive(E, d)


if __name__ == "__main__":
    rows = propose(hesse(), 3)
    if not rows:
        raise RuntimeError("No proposal accepted")
    Path("hesse.json").write_text(json.dumps(rows, indent=1) + "\n")
    print("Recovered", len(rows), "exact positive probabilities")
