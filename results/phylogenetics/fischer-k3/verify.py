#!/usr/bin/env python3
"""Independent exact checks for fischer-k3.

This program shares no code with the certificate programs in replay/. It has its own
tree generator, Fitch scorer and Sankoff counter, and uses integer arithmetic only.

  A  Shape counts used in the coverage ledger (unlabelled unrooted binary trees).
  B  Lemma 3.1, the shared-cherry identity, on every pair of trees with 6 leaves
     and on random pairs with 8 and 9 leaves.
  C  Lemma 4.3, the one-tip bound, on every character of random trees.
  D  Lemma 4.4, the unique-optimum construction, on random trees with 12-14 leaves.
  E  Theorem 7.1: the parsimony histogram formula and the quartet margin formula.
  F  Delta_3 > 0 on random rival trees at 12 and 13 leaves (sampled evidence only).

Only A, B, C, D and E check statements exactly. F is a sanity check, not part of the proof.
"""
import random
from functools import lru_cache
from itertools import combinations
from math import comb

SEED = 20261127
rng = random.Random(SEED)

# ---------------------------------------------------------------- trees
# An unrooted binary tree is an adjacency dict. Leaves are 0..n-1, internal vertices >= n.


def random_tree(n, r=rng):
    adj = {0: {n}, 1: {n}, 2: {n}, n: {0, 1, 2}}
    nxt = n + 1
    for leaf in range(3, n):
        edges = [(u, v) for u in adj for v in adj[u] if u < v]
        u, v = r.choice(edges)
        w = nxt
        nxt += 1
        adj[u].remove(v); adj[v].remove(u)
        adj[w] = {u, v, leaf}; adj[u].add(w); adj[v].add(w); adj[leaf] = {w}
    return adj


def all_trees(n):
    """Every labelled unrooted binary tree on n leaves, by stepwise insertion."""
    trees = [{0: {n}, 1: {n}, 2: {n}, n: {0, 1, 2}}]
    for leaf in range(3, n):
        nxt = []
        for t in trees:
            for u, v in [(u, v) for u in t for v in t[u] if u < v]:
                s = {x: set(y) for x, y in t.items()}
                w = max(s) + 1
                s[u].remove(v); s[v].remove(u)
                s[w] = {u, v, leaf}; s[u].add(w); s[v].add(w); s[leaf] = {w}
                nxt.append(s)
        trees = nxt
    return trees


def splits(adj, n):
    """Set of nontrivial splits, each as the frozenset side not containing leaf 0."""
    out = set()
    for u in adj:
        for v in adj[u]:
            side, stack, seen = set(), [v], {u, v}
            while stack:
                x = stack.pop()
                if x < n:
                    side.add(x)
                for y in adj[x]:
                    if y not in seen:
                        seen.add(y); stack.append(y)
            if 1 < len(side) < n - 1 and 0 not in side:
                out.add(frozenset(side))
    return out


def fitch(adj, n, f):
    """Parsimony score of character f (tuple of 0/1 over leaves) by the Fitch rule."""
    root = n  # an internal vertex
    def go(x, parent):
        if x < n:
            return (1 << f[x]), 0
        sets, cost = [], 0
        for y in adj[x]:
            if y != parent:
                s, c = go(y, x)
                sets.append(s); cost += c
        s = sets[0]
        for t in sets[1:]:
            if s & t:
                s &= t
            else:
                s |= t; cost += 1
        return s, cost
    # The root has three children; fold them pairwise, which is exact for Fitch on binary sets.
    return go(root, None)[1]


def sankoff_count(adj, n, f):
    """(minimum score, number of optimal vertex assignments) by the Sankoff recurrence."""
    root = n
    def go(x, parent):
        if x < n:
            return {f[x]: (0, 1)}
        table = {0: (0, 1), 1: (0, 1)}
        for y in adj[x]:
            if y == parent:
                continue
            child = go(y, x)
            new = {}
            for s in (0, 1):
                best, ways = None, 0
                for t, (c, w) in child.items():
                    c2 = c + (s != t)
                    if best is None or c2 < best:
                        best, ways = c2, w
                    elif c2 == best:
                        ways += w
                new[s] = (table[s][0] + best, table[s][1] * ways)
            table = new
        return table
    t = go(root, None)
    best = min(c for c, _ in t.values())
    return best, sum(w for c, w in t.values() if c == best)


def characters(n):
    for m in range(1 << n):
        yield tuple((m >> i) & 1 for i in range(n))


def delta(t, u, n, k):
    total = 0
    for f in characters(n):
        if fitch(t, n, f) == k:
            total += fitch(u, n, f) - k
    return total


def is_cherry(adj, a, b):
    return next(iter(adj[a])) == next(iter(adj[b]))


def delete_leaves(adj, n, gone):
    """Delete leaves in `gone`, suppress degree-two vertices, relabel leaves 0..n'-1."""
    a = {x: set(y) for x, y in adj.items()}
    for g in gone:
        (p,) = a.pop(g)
        a[p].discard(g)
    changed = True
    while changed:
        changed = False
        for x in list(a):
            if x >= n and len(a[x]) == 2:
                y, z = a.pop(x)
                a[y].discard(x); a[z].discard(x); a[y].add(z); a[z].add(y)
                changed = True
    keep = sorted(x for x in a if x < n)
    inner = sorted(x for x in a if x >= n)
    m = len(keep)
    name = {x: i for i, x in enumerate(keep)}
    name.update({x: m + i for i, x in enumerate(inner)})
    return {name[x]: {name[y] for y in ys} for x, ys in a.items()}, m


# ---------------------------------------------------------------- A: shape counts

def check_shape_counts():
    # Rooted binary shapes (Wedderburn-Etherington numbers), then unrooted shapes by
    # rooting at the unique centroid vertex or centroid edge.
    N = 21
    R = [0] * (N + 1)
    R[1] = 1
    for m in range(2, N + 1):
        s = 0
        for a in range(1, (m - 1) // 2 + 1):
            s += R[a] * R[m - a]
        if m % 2 == 0:
            s += R[m // 2] * (R[m // 2] + 1) // 2
        R[m] = s

    def multiset3(parts_limit, total):
        # unordered triples (a<=b<=c) with a+b+c=total, each < total/2 (centroid vertex)
        count = 0
        for a in range(1, total):
            for b in range(a, total):
                c = total - a - b
                if c < b:
                    break
                if 2 * c >= total:
                    continue
                if a == b == c:
                    count += comb(R[a] + 2, 3)
                elif a == b:
                    count += R[a] * (R[a] + 1) // 2 * R[c]
                elif b == c:
                    count += R[a] * (R[b] * (R[b] + 1) // 2)
                else:
                    count += R[a] * R[b] * R[c]
        return count

    expected = {12: 37, 13: 66, 14: 135, 15: 265, 16: 552, 17: 1132, 18: 2410,
                19: 5098, 20: 11020, 21: 23846}
    for n, want in expected.items():
        got = multiset3(None, n)
        if n % 2 == 0:
            h = n // 2
            got += R[h] * (R[h] + 1) // 2  # centroid edge with two halves of size n/2
        assert got == want, (n, got, want)
    # Brute-force cross-check of the formula on small n by canonical forms.
    def canon(adj, n):
        def rooted(x, p):
            if x < n:
                return "()"
            return "(" + "".join(sorted(rooted(y, x) for y in adj[x] if y != p)) + ")"
        best = None
        for x in adj:
            if x >= n:
                c = rooted(x, None)
                best = c if best is None or c < best else best
        return best
    for n in range(6, 10):
        shapes = {canon(t, n) for t in all_trees(n)}
        got = multiset3(None, n) + (R[n // 2] * (R[n // 2] + 1) // 2 if n % 2 == 0 else 0)
        assert len(shapes) == got, (n, len(shapes), got)
    print("A  shape counts 12-21 match the ledger (37 ... 23,846); formula agrees with brute force for n = 6-9")


# ---------------------------------------------------------------- B: shared-cherry identity

def check_cherry_identity():
    checked = 0
    for n, pairs in ((6, None), (8, 60), (9, 15)):
        if pairs is None:
            trees = all_trees(n)
            candidates = [(t, u) for t in trees for u in trees
                          if is_cherry(t, 0, 1) and is_cherry(u, 0, 1)]
        else:
            candidates = []
            while len(candidates) < pairs:
                t, u = random_tree(n), random_tree(n)
                if is_cherry(t, 0, 1) and is_cherry(u, 0, 1):
                    candidates.append((t, u))
        for t, u in candidates:
            t1, m1 = delete_leaves(t, n, [1]); u1, _ = delete_leaves(u, n, [1])
            t2, m2 = delete_leaves(t, n, [0, 1]); u2, _ = delete_leaves(u, n, [0, 1])
            for k in (1, 2, 3):
                lhs = delta(t, u, n, k)
                rhs = delta(t1, u1, m1, k) + 2 * delta(t2, u2, m2, k - 1)
                assert lhs == rhs, (n, k, lhs, rhs)
                checked += 1
    print(f"B  shared-cherry identity holds in all {checked:,} cases (k = 1, 2, 3; n = 6 exhaustive, 8 and 9 random)")


# ---------------------------------------------------------------- C: one-tip bound

def check_one_tip():
    count = 0
    for n in (7, 9, 11):
        for _ in range(4):
            t = random_tree(n)
            score = {f: fitch(t, n, f) for f in characters(n)}
            for f, s in score.items():
                for i in range(n):
                    g = list(f); g[i] ^= 1
                    assert abs(score[tuple(g)] - s) <= 1
                    count += 1
    print(f"C  one-tip bound holds on all {count:,} single-leaf flips checked")


# ---------------------------------------------------------------- D: unique optimum

def check_unique_optimum():
    hits = 0
    for n in (12, 13, 14):
        for _ in range(6):
            t = random_tree(n)
            parent = {x: next(iter(t[x])) for x in range(n)}
            for u in [x for x in t if x >= n]:
                for v in [y for y in t[u] if y >= n and y > u]:
                    near = {u, v} | t[u] | t[v]
                    side = {v}; stack = [v]
                    while stack:
                        x = stack.pop()
                        for y in t[x]:
                            if y not in side and y != u:
                                side.add(y); stack.append(y)
                    base = [1 if x in side else 0 for x in range(n)]
                    for i, j in combinations(range(n), 2):
                        p, q = parent[i], parent[j]
                        if p == q or q in t[p] or p in near or q in near:
                            continue
                        if any(p in t[w] and q in t[w] and (u in t[w] or v in t[w]) for w in t if w >= n):
                            continue
                        f = list(base); f[i] ^= 1; f[j] ^= 1
                        best, ways = sankoff_count(t, n, tuple(f))
                        assert best == 3 and ways == 1, (n, best, ways)
                        hits += 1
    print(f"D  all {hits:,} constructed characters have score 3 with a unique optimal extension")


# ---------------------------------------------------------------- E: histogram and quartet formula

def S_coeff(m, j):
    if j < 0 or m - j - 1 < j:
        return 0
    return 2 ** j * comb(m - j - 1, j)


def H_coeff(m, j):
    return 2 * S_coeff(m, j) + 2 * S_coeff(m - 1, j - 1)


def quartet_pair(n, r, rs):
    """T with r disjoint pendant balanced quartets, and U with every quartet re-paired."""
    assert n >= 4 * r + 1
    t = random_tree(n - 3 * r, rs)   # leaves 0..n-3r-1; the last r leaves become quartets
    # relabel internal vertices out of the way
    shift = 4 * n
    t = {(x if x < n - 3 * r else x + shift): {(y if y < n - 3 * r else y + shift) for y in ys} for x, ys in t.items()}
    u = {x: set(y) for x, y in t.items()}
    free = n - 3 * r
    nxt = 10 * n
    for q in range(r):
        anchor = n - 3 * r - 1 - q
        a, b, c, d = anchor, free, free + 1, free + 2
        free += 3
        for tree, (p1, p2) in ((t, ((a, b), (c, d))), (u, ((a, c), (b, d)))):
            (att,) = tree.pop(anchor)
            tree[att].discard(anchor)
            root, c1, c2 = nxt, nxt + 1, nxt + 2
            tree[att].add(root)
            tree[root] = {att, c1, c2}
            tree[c1] = {root, *p1}; tree[c2] = {root, *p2}
            for x in p1:
                tree[x] = {c1}
            for x in p2:
                tree[x] = {c2}
        nxt += 3
    # compact internal labels to >= n
    def compact(tree):
        inner = sorted(x for x in tree if x >= n)
        name = {x: x for x in tree if x < n}
        name.update({x: n + i for i, x in enumerate(inner)})
        return {name[x]: {name[y] for y in ys} for x, ys in tree.items()}
    return compact(t), compact(u)


def check_quartets():
    # Histogram of a tree on m leaves equals 2 S_m + 2x S_{m-1}, independent of topology.
    for m in range(3, 11):
        for _ in range(3):
            t = random_tree(m)
            hist = {}
            for f in characters(m):
                s = fitch(t, m, f)
                hist[s] = hist.get(s, 0) + 1
            for j in range(m):
                assert hist.get(j, 0) == H_coeff(m, j), (m, j)
    # Margin formula sum_k Delta_k x^k = 2 r x (1-x) H_{n-4}(x).
    cases = 0
    for n, r in ((8, 1), (9, 1), (9, 2), (10, 1), (10, 2), (11, 2)):
        for _ in range(3):
            t, u = quartet_pair(n, r, rng)
            for k in range(0, n):
                want = 2 * r * (H_coeff(n - 4, k - 1) - H_coeff(n - 4, k - 2))
                assert delta(t, u, n, k) == want, (n, r, k)
                cases += 1
    # Coefficient monotonicity used in the proof: [x^{k-1}]H > [x^{k-2}]H for n >= 3k+3.
    for k in range(1, 60):
        for n in range(3 * k + 3, 3 * k + 60):
            assert H_coeff(n - 4, k - 1) > H_coeff(n - 4, k - 2)
    print(f"E  histogram formula (m = 3-10) and quartet margin formula ({cases} cases) hold; monotonicity checked for k < 60")


# ---------------------------------------------------------------- F: sampled evidence

def nni_neighbours(adj, n):
    out = []
    for u in adj:
        for v in adj[u]:
            if u < v and u >= n and v >= n:
                a = next(x for x in adj[u] if x != v)
                for c in [x for x in adj[v] if x != u]:
                    s = {x: set(y) for x, y in adj.items()}
                    s[u].remove(a); s[a].remove(u); s[v].remove(c); s[c].remove(v)
                    s[u].add(c); s[c].add(u); s[v].add(a); s[a].add(v)
                    out.append(s)
    return out


def check_sampled():
    smallest = None
    tested = 0
    for n in (12, 13):
        for _ in range(2):
            t = random_tree(n)
            rivals = nni_neighbours(t, n)[:6] + [random_tree(n) for _ in range(3)]
            st = splits(t, n)
            scores = {f: fitch(t, n, f) for f in characters(n)}
            for u in rivals:
                if splits(u, n) == st:
                    continue
                d = sum(fitch(u, n, f) - 3 for f, s in scores.items() if s == 3)
                assert d > 0, (n, d)
                smallest = d if smallest is None else min(smallest, d)
                tested += 1
    print(f"F  Delta_3 > 0 on {tested} sampled rivals at n = 12, 13 (smallest margin {smallest}); evidence only")


if __name__ == "__main__":
    check_shape_counts()
    check_cherry_identity()
    check_one_tip()
    check_unique_optimum()
    check_quartets()
    check_sampled()
    print("All independent checks passed.")
