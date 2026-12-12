"""Small examples for the exact phase-I fallback."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from construct import construct, phase_one
from mixture import F, I, verify, projector


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert phase_one([[1, 0], [0, 1]], [-1, 1]) is None
    tests = {
        "one effect": [I],
        "zero and two outcomes": [[0] * 9, [1, 0, 0] + [0] * 6, [0, 1, 1] + [0] * 6],
    }
    tests["three basis rays"] = [[int(i == j) for j in range(9)] for i in range(3)]
    A = projector([(1, 0), (0, 1), (0, 0)], 1)
    tests["complex binary"] = [A, [a - b for a, b in zip(I, A)]]
    tests["classical fractions"] = [[F(k, 6) * x for x in I] for k in (1, 2, 3)]
    for name, E in tests.items():
        rows = construct(E, 1, accelerate=False)
        verify(E, 1, rows)
        print(name, len(rows), "positive terms, exact")


if __name__ == "__main__":
    main()
