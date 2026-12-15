"""Compare static sign constraints with a direct simulation of gas spread."""

from collections import deque
from itertools import combinations, product


def subsets(s):
    t = s
    while True:
        yield t
        if not t:
            break
        t = (t - 1) & s


def label_test(invisible, adj, spread):
    # Mark positive full vertices. Generate only incident constraints.
    marks = {}
    queue = deque((p, u, 1) for p, u in invisible.items())
    singleton = False
    while queue:
        p, x, sign = queue.popleft()
        if (p, x) in marks:
            if marks[p, x] != sign:
                return False, False
            continue
        marks[p, x] = sign
        if sign == 1:
            singleton |= x.bit_count() == 1
            for y in subsets(invisible[p] & ~spread[x]):
                queue.append((p, y, -1))
        else:
            for q in adj[p]:
                need = invisible[p] & invisible[q] & ~x
                for extra in subsets(invisible[q] & ~need):
                    queue.append((q, need | extra, 1))
    return True, not singleton


def direct(invisible, adj, spread):
    # Here the search stores states AFTER the spread, and measures gas
    # immediately after a move before spreading.
    queue = deque(invisible.items())
    seen = set(queue)
    least = min(x.bit_count() for x in invisible.values())
    while queue:
        p, x = queue.popleft()
        for q in adj[p]:
            left = x & invisible[q]
            least = min(least, left.bit_count())
            new = (q, spread[left] & invisible[q])
            if new not in seen:
                seen.add(new)
                queue.append(new)
    return least > 0, least > 1


def check(n, edges, ell):
    nb = [1 << i for i in range(n)]
    for i, j in edges:
        nb[i] |= 1 << j
        nb[j] |= 1 << i
    full = (1 << n) - 1
    spread = [0] * (full + 1)
    for x in range(1, full + 1):
        bit = x & -x
        spread[x] = spread[x - bit] | nb[bit.bit_length() - 1]
    balls = nb[:]
    for _ in range(ell - 1):
        balls = [spread[v] for v in balls]
    moves = [[j for j in range(n) if v >> j & 1] for v in nb]
    inference = n
    for k in range(n):
        invisible, adj = {}, {}
        for p in product(range(n), repeat=k):
            u = full
            for t in p:
                u &= ~balls[t]
            invisible[p] = u
            adj[p] = list(product(*(moves[t] for t in p)))
        a, b = label_test(invisible, adj, spread)
        assert (a, b) == direct(invisible, adj, spread)
        if not b:
            inference = min(k, inference)
        if not a:
            return k, inference
    return n, inference


count = gaps = 0
for n in range(1, 6):
    pairs = list(combinations(range(n), 2))
    for mask in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if mask >> i & 1]
        for ell in (1, 2):
            c, i = check(n, edges, ell)
            assert c - i in (0, 1)
            gaps += c - i
            count += 1
print(f"Label and gas tests agree in {count} graph-visibility cases. Gaps: {gaps}.")
for n in range(3, 10):
    for ell in (1, 2, 3):
        c, i = check(n, [(j, (j + 1) % n) for j in range(n)], ell)
        assert c == 1 + (n > 2 * ell + 2) and i == 1 + (n > 2 * ell + 3)
print("Cycle formula checked for orders 3 through 9 and visibility 1 through 3.")
