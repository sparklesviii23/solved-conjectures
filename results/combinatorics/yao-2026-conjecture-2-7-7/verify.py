"""All systems of predecessor subsets and ranks with a fixed processing order."""

from itertools import combinations, product


def choices(i):
    for size in range(i + 1):
        for subset in combinations(range(i), size):
            for rank in range(size + 1):
                yield subset, rank


def insert(system):
    order = []
    for i, (subset, rank) in enumerate(system):
        positions = [j for j, s in enumerate(order) if s in subset]
        assert len(positions) == len(subset)
        order.insert(positions[rank - 1] + 1 if rank else 0, i)
    return order


def verify(n):
    count = 0
    for system in product(*(choices(i) for i in range(n))):
        order = insert(system)
        assert sorted(order) == list(range(n))
        for i, (subset, rank) in enumerate(system):
            # Read the split of the other column-zero neighbors in the wedge.
            column = [s for s in order if s == i or s in subset]
            assert column.index(i) == rank
            assert len(column) - column.index(i) - 1 == len(subset) - rank
        count += 1
    print(f"n={n}: all {count} ordered systems passed.")
    return count


if __name__ == "__main__":
    assert [verify(n) for n in range(1, 6)] == [1, 3, 24, 480, 23040]
    print(
        "The check covers the permutation step. The triangulation argument is in paper.tex."
    )
