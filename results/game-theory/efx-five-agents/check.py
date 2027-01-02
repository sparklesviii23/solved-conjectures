"""Small executable illustrations of the two constructions in ordering.md.

All inputs below have integer values. Slot indices and item indices start at zero.
Matching is implemented by exhaustive search for clarity on the small test cases.
Run with Python 3 and assertions enabled.
"""
from itertools import permutations
from random import Random


def value(row, bundle):
    return sum(row[g] for g in bundle)


def threshold(row, slots):
    return max([0] + [value(row, slot) - min(row[g] for g in slot)
                      for slot in slots if slot])


def verify(rows, allocation):
    assert sorted(g for slot in allocation for g in slot) == list(range(len(rows[0])))
    for row, own in zip(rows, allocation):
        assert value(row, own) >= threshold(row, allocation)


def reserve(rows, head_size, blocks):
    """The last row is secret until final choice."""
    n = len(rows)
    slots = [[] for _ in rows]
    if head_size <= n:
        for i in range(head_size):
            slots[i].append(i)
    else:
        assert head_size <= n + 2
        left = list(range(head_size))
        for i, row in enumerate(rows[:-1]):
            g = max(left, key=row.__getitem__)
            left.remove(g)
            slots[i].append(g)
        if len(left) == 3:
            def best(floor, size):
                candidates = []
                for p in permutations(range(size)):
                    own = [value(r, slots[j]) for r, j in zip(rows[:-1], p)]
                    if all(a >= b for a, b in zip(own, floor)):
                        candidates.append((sum(own), p, own))
                return max(candidates)

            initial = [value(r, slot) for r, slot in zip(rows[:-1], slots)]
            _, _, floor = best(initial, n-1)
            for z in left:
                pair = [g for g in left if g != z]
                if any(value(r, pair) > u for r, u in zip(rows[:-1], floor)):
                    slots[-1] = pair
                    _, p, _ = best(floor, n)
                    assert p[-1] != n-1
                    slots[p[-1]].append(z)
                    break
            else:
                slots[-1] = left
        else:
            slots[-1] = left

    def audit():
        utility = [[value(row, slot) for slot in slots] for row in rows[:-1]]
        floor = [threshold(row, slots) for row in rows[:-1]]
        available = {}
        for indices in permutations(range(n)):
            own = [a[j] for a, j in zip(utility, indices)]
            if all(a >= b for a, b in zip(own, floor)):
                free = indices[-1]
                available[free] = max((sum(own), indices), available.get(free, (-1, ())))
        assert len(available) == n
        return available

    choices = audit()
    cursor = head_size
    for size in blocks:
        assert size in (1, 2)
        block = list(range(cursor, cursor + size))
        assert all(row[j] >= row[g] for row in rows[:-1]
                   for j in range(cursor) for g in block)
        pick = max(choices.values())[1]
        free = pick[-1]
        if size == 2:
            good = next((g for g in block if any(
                value(row, slots[free]) + row[g] > value(row, slots[j])
                for row, j in zip(rows[:-1], pick))), None)
            if good is not None:
                slots[free].append(good)
                block.remove(good)
                new = max(audit().values())[1][-1]
                assert new != free
                free = new
        slots[free].extend(block)
        choices = audit()
        cursor += size
    favorite = max(range(n), key=lambda j: value(rows[-1], slots[j]))
    return [slots[j] for j in choices[favorite][1]]


def run(rows, goods):
    """Optimal permutation of the current bundles removes all envy cycles."""
    n = len(rows)
    slots = [[] for _ in rows]
    stages = []
    for g in goods:
        # Keep each agent at least as well off as in their current assignment.
        def improvements():
            for p in permutations(range(n)):
                delta = [value(r, slots[j]) - value(r, old)
                         for r, old, j in zip(rows, slots, p)]
                if min(delta) >= 0:
                    yield sum(delta), p

        order = max(improvements())[1]
        slots = [slots[j] for j in order]
        stages.append([slot[:] for slot in slots])
        free = next(j for j in range(n) if all(
            value(row, slots[j]) <= value(row, own) for row, own in zip(rows, slots)))
        slots[free].append(g)
    stages.append(slots)
    return stages


def opposite(rows, cut):
    m = len(rows[0])
    left = run(rows[:cut], range(m))
    right = run(rows[cut:], reversed(range(m)))
    for j in range(m + 1):
        if max(map(len, left[j])) >= max(map(len, right[m - j])):
            return left[j] + right[m - j]
    raise AssertionError("Missing crossing")


if __name__ == "__main__":
    rng = Random(1559)
    for trial in range(250):
        n = 5
        head = rng.choice([0, n, n + 1, n + 2])
        blocks = [rng.choice([1, 2]) for _ in range(7)]
        m = head + sum(blocks)
        rows = []
        for i in range(n - 1):
            values = sorted((rng.randrange(12) for _ in range(m)), reverse=True)
            row = []
            for size in [head] + blocks:
                part, values = values[:size], values[size:]
                rng.shuffle(part)
                row.extend(part)
            rows.append(row)
        rows.append([rng.randrange(100) for _ in range(m)])
        verify(rows, reserve(rows, head, blocks))

        cut = rng.randrange(1, n)
        rows = [sorted((rng.randrange(12) for _ in range(m)), reverse=i < cut)
                for i in range(n)]
        verify(rows, opposite(rows, cut))
    print("PASS 250 five-agent examples per construction")
