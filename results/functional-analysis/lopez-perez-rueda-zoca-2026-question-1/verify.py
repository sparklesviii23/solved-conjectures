"""Exact finite checks of the subtree bounds in the CPCP case."""

from itertools import product

DEPTH = 3
UNIT = 1 << (DEPTH + 4)
QUARTER = UNIT // 4
ETA_BOUND = UNIT // 8
# Two indices, each offering two alternatives. Probabilities are 1/3 and 2/3.
trees = [()]
for depth in range(1, DEPTH + 1):
    trees.extend(product(range(4), repeat=depth))
tests = trees[1:]


def tolerance(node):
    return UNIT >> (len(node) + 4)


def sample_value(t, v):
    if v[: len(t)] == t:
        return UNIT + (sum(v) % 2) * tolerance(t)
    return QUARTER * (-1 if (sum(v) + sum(t)) % 2 else 1)


def check():
    # The array of values represents h_t(x_v) on all original nodes.
    values = {v: [sample_value(t, v) for t in tests] for v in trees}
    count = 0
    for decisions in product(range(4), repeat=2**DEPTH - 1):
        chosen = [()]
        for i, decision in enumerate(decisions):
            chosen += [chosen[i] + (decision // 2,), chosen[i] + (2 + decision % 2,)]
        retained = set(chosen)
        # Means times 3^(remaining depth), in units of 1/UNIT.
        means = {}
        for i in reversed(range(len(chosen))):
            v = chosen[i]
            if len(v) == DEPTH:
                means[v] = values[v]
            else:
                left, right = chosen[2 * i + 1 : 2 * i + 3]
                means[v] = [x + 2 * y for x, y in zip(means[left], means[right])]
            den = 3 ** (DEPTH - len(v))
            for t, num in zip(tests, means[v]):
                eps = tolerance(t)
                offset = eps if t in retained else ETA_BOUND
                if t not in retained:
                    assert abs(num) <= den * QUARTER
                # Both signs of the mean and all allowed background values.
                assert abs(num) + den * offset <= den * (UNIT + 2 * eps)
                if v == t:
                    # Include the offset from a separately chosen center.
                    assert num - den * (offset + eps) >= den * (UNIT - 2 * eps)
                count += 1
    print("Subtrees:", 4 ** (2**DEPTH - 1))
    print("Mean and functional pairs:", count)


if __name__ == "__main__":
    check()
