"""Compare the labelled-subset rule to a full alternating state calculation."""

from itertools import combinations, permutations
from collections import deque


def subsets(v, k):
    return [frozenset(c) for size in range(k + 1) for c in combinations(v, size)]


def next_sets(v, m, limit):
    for x in v - m:
        if len(m) < limit:
            yield m | {x}
        for y in m:
            yield (m - {y}) | {x}


def closure(v, family):
    # The marker -1 is not a vertex. Loop at -1 allowed.
    red = subsets(v, 3)[1:]
    labels = {
        m: (v - m) | {-1} if any(e <= m for e in family) else frozenset() for m in red
    }
    neighbors = {m: list(next_sets(v, m, 3)) for m in red}
    stages = 0
    while True:
        additions = []
        for m in red:
            symbols = (v - m) | {-1}
            for b in symbols - labels[m]:
                covered = set()
                for t in neighbors[m]:
                    if b in labels[t]:
                        covered.update(labels[t])
                if symbols <= covered:
                    additions.append((m, b))
        if not additions:
            break
        stages += 1
        for m, b in additions:
            labels[m] = labels[m] | {b}
    return labels, stages


def board(v):
    # A full state consists of the two token sets and the player to move.
    states = [
        (m, b, turn)
        for m in subsets(v, 3)
        for b in subsets(v - m, 2)
        for turn in (0, 1)
    ]
    idx = {s: i for i, s in enumerate(states)}
    reverse = [[] for _ in states]
    degree = []
    for i, (m, b, turn) in enumerate(states):
        successors = [(m, b, 1 - turn)]  # pass
        if turn:
            successors.extend((m, c, 0) for c in next_sets(v - m, b, 2))
        else:
            successors.extend((r, b, 1) for r in next_sets(v - b, m, 3))
        degree.append(len(successors))
        for t in successors:
            reverse[idx[t]].append(i)
    return states, idx, reverse, degree


def test(v, data, family):
    labels, stages = closure(v, family)
    states, idx, reverse, degree = data
    won = [any(e <= m for e in family) for m, b, turn in states]
    remaining = degree[:]
    todo = deque(i for i, yes in enumerate(won) if yes)
    while todo:
        for i in reverse[todo.popleft()]:
            if won[i]:
                continue
            remaining[i] -= 1
            if states[i][2] == 0 or remaining[i] == 0:
                won[i] = True
                todo.append(i)
    empty = frozenset()
    expected = won[idx[empty, empty, 0]]
    assert expected == (empty in family or any(-1 in labels[frozenset([x])] for x in v))
    for m, colors in labels.items():
        for b in (v - m) | {-1}:
            initial = empty if b == -1 else frozenset([b])
            partners = [initial] + [initial | {c} for c in v - m - initial]
            assert (b in colors) == all(won[idx[m, pair, 0]] for pair in partners)
    return expected, stages


def representatives(n):
    v = frozenset(range(n))
    pairs = [frozenset(c) for c in combinations(v, 2)]
    triples = [frozenset(c) for c in combinations(v, 3)]
    seen = set()
    for bits in range(1 << len(pairs)):
        small = [e for i, e in enumerate(pairs) if bits >> i & 1]
        free = [t for t in triples if all(not e <= t for e in small)]
        for mask in range(1 << len(free)):
            family = frozenset(small + [e for i, e in enumerate(free) if mask >> i & 1])
            if family in seen:
                continue
            orbit = {
                frozenset(frozenset(perm[x] for x in e) for e in family)
                for perm in permutations(range(n))
            }
            seen.update(orbit)
            yield family, len(orbit)


if __name__ == "__main__":
    for n in range(1, 6):
        v = frozenset(range(n))
        data = board(v)
        reps = total = wins = 0
        for family, size in representatives(n):
            wins += test(v, data, family)[0] * size
            total += size
            reps += 1
        for edge in [frozenset(), frozenset([0])]:
            assert test(v, data, [edge])[0]
        print(
            "Vertices:",
            n,
            "antichains of pairs and triples:",
            total,
            "representatives:",
            reps,
            "Maker wins:",
            wins,
        )
    for k in range(4, 7):
        v = frozenset(range(2 * k))
        family = [frozenset((i, (i + 1) % k, i + k)) for i in range(k)]
        won, rounds = test(v, board(v), family)
        assert won
        print("Loose cycle length:", k, "Maker wins, closure rounds:", rounds)
