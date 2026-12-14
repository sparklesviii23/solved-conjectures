"""Implementation of the graph rule and independent finite-field checks.

Vertices are numbered in topological order, starting at zero.
parents[j] contains the strict parents of j, and gamma is diag(C)/2.
The rule uses only equality of entries in gamma.
"""
from functools import lru_cache
from itertools import combinations
from random import Random


def graph_rule(parents, gamma):
    n = len(gamma)
    anc = []
    homogeneous = []
    for j in range(n):
        assert all(0 <= p < j for p in parents[j])
        earlier = [u for p in parents[j] for u in anc[p]]
        anc.append(frozenset(earlier + [j]))
        homogeneous.append(
            all(homogeneous[p] and gamma[p] == gamma[j] for p in parents[j])
            and len(earlier) == len(set(earlier))
        )

    @lru_cache(None)
    def through(j, p):
        if j == p:
            return True
        # The call only concerns pairs with intersecting ancestor sets.
        if j not in anc[p]:
            return False
        return all(through(j, t) for t in parents[p] if anc[t] & anc[j])

    @lru_cache(None)
    def depends(i, j, S):
        assert i != j and i not in S and j not in S
        if i > j:
            return depends(j, i, S)
        k = max(S, default=-1)
        if k > j:
            T = S - {k}
            return (depends(i, j, T)
                    or (depends(i, k, T) and depends(j, k, T)))
        L = {i} | {u for u in S if depends(i, u, S - {u})}
        for p in parents[j]:
            if p == i or (p not in S and depends(i, p, S)):
                return True
            B = {u for u in L if anc[u] & anc[p]}
            for u in B:
                if any(u != w and u in anc[w] for w in B):
                    continue
                if not homogeneous[u] or not through(u, p):
                    return True
        return False

    return depends


# These modular examples check algebraic identities, not real positive
# definiteness. The proof of the real graph criterion is in paper.tex.
P = 2**31 - 1


def sample(parents, gamma, rng):
    n = len(gamma)
    A = [[0]*n for _ in range(n)]
    S = [[int(i == j) for j in range(n)] for i in range(n)]
    used = set(gamma)
    for j in range(n):
        if not parents[j]:
            A[j][j] = -gamma[j]
            continue
        for _ in range(256):
            rate = rng.randrange(1, P)
            if rate in used or P-rate in used:
                continue
            w = {k: rng.randrange(1, P) for k in sorted(parents[j])}
            x = []
            for i in range(j):
                numerator = sum(S[i][k]*v for k, v in w.items())
                numerator += sum(A[i][k]*x[k] for k in parents[i])
                x.append(numerator * pow(rate-A[i][i], -1, P) % P)
            form = sum(x[k]*v for k, v in w.items()) % P
            if form == 0:
                continue
            z = (rate-gamma[j])*pow(form, -1, P) % P
            scale = pow(z, (P+1)//4, P)
            if scale*scale % P == z:
                break
        else:
            raise ArithmeticError("No square scale found.")
        used.add(rate)
        A[j][j] = -rate
        for k, v in w.items():
            A[j][k] = scale*v % P
        for i in range(j):
            S[i][j] = S[j][i] = scale*x[i] % P
    for i in range(n):
        for j in range(i+1):
            r = sum(A[i][k]*S[k][j] + A[j][k]*S[k][i] for k in range(n))
            assert (r + 2*gamma[i]*(i == j)) % P == 0
    return S


def partitions(n, old=()):
    if len(old) == n:
        yield old
        return
    for g in range(1, max(old, default=0)+2):
        yield from partitions(n, old+(g,))


def compare(parents, gamma, rng):
    n = len(gamma)
    dep = graph_rule(parents, gamma)
    cov = sample(parents, gamma, rng)

    @lru_cache(None)
    def cond(i, j, S):
        if not S:
            return cov[i][j]
        k = min(S)
        T = S - {k}
        return (cond(i, j, T)-cond(i, k, T)*cond(j, k, T)
                * pow(cond(k, k, T), -1, P)) % P

    count = zeros = 0
    for i, j in combinations(range(n), 2):
        remaining = sorted(set(range(n)) - {i, j})
        for size in range(n-1):
            for subset in combinations(remaining, size):
                S = frozenset(subset)
                result = dep(i, j, S)
                assert result == bool(cond(i, j, S)), (parents, gamma, i, j, S)
                zeros += not result
                count += 1
    dep.cache_clear()
    cond.cache_clear()
    return count, zeros


def main():
    if not __debug__:
        raise RuntimeError("Run without -O.")
    rng = Random(555)
    for n in (4, 5):
        scenarios = list(partitions(n)) if n == 4 else [(1,)*n, tuple(range(1, n+1))]
        edges = list(combinations(range(n), 2))
        tests = zeros = 0
        for mask in range(1 << len(edges)):
            parents = [set() for _ in range(n)]
            for idx, (i, j) in enumerate(edges):
                if mask >> idx & 1:
                    parents[j].add(i)
            for gamma in scenarios:
                count, z = compare(parents, gamma, rng)
                tests += count
                zeros += z
        print(n, "vertices,", len(scenarios), "noise patterns,", tests,
              "comparisons,", zeros, "zeros.")
    rng = Random(705)
    extra = 0
    for n in range(6, 10):
        for _ in range(18):
            density = rng.random()
            parents = [{u for u in range(j) if rng.random() < density}
                       for j in range(n)]
            gamma = [rng.randint(1, rng.randint(1, 3)) for j in range(n)]
            extra += compare(parents, gamma, rng)[0]
    print(extra, "additional comparisons on 72 graphs of orders 6 through 9.")
    print("Graph predictions agree with the modular evaluations.")


if __name__ == "__main__":
    main()
