"""Exact deterministic exercise for the D <= E exchange in two-levels.md.

Only the low-price exchange and the associated insertion bound are tested.
The price-sweep existence argument and large-price exchange are mathematical.
"""
from collections import Counter
from fractions import Fraction as F
from random import Random


def bound(alpha, rho, tokens, E, D, high, low):
    """Raise if an output state fails an ordinary deletion inequality."""
    n = len(alpha)

    def value(i, col):
        return alpha[i]*tokens[col] + low[col] + rho[i]*high[col]

    def accepts(i, own, col):
        base = value(i, own)
        other = value(i, col)
        return ((not high[col] or other-rho[i] <= base)
                and (not low[col] or other-1 <= base))

    def efx(matching):
        return all(accepts(i, matching[i], j)
                   for i in range(n) for j in range(n))

    def insert(count, stats):
        assert count < E
        matching = list(range(n))
        assert efx(matching)
        while count:
            # Try all possible single additions first.
            for j in range(n):
                low[j] += 1
                if efx(matching):
                    count -= 1
                    stats['insertions'] += 1
                    break
                low[j] -= 1
            else:
                # Any cycle of visible strict envy can be rotated.
                def cycle(path):
                    i = path[-1]
                    for j, slot in enumerate(matching):
                        if high[slot] and rho[i] < 1:
                            continue
                        if value(i, slot) <= value(i, matching[i]):
                            continue
                        if j in path:
                            return path[path.index(j):]
                        hit = cycle(path+[j])
                        if hit:
                            return hit
                    return None

                found = next((p for i in range(n) if (p := cycle([i]))), None)
                assert found, (alpha, rho, tokens, E, D, high, low)
                old = matching.copy()
                for i, j in zip(found, found[1:]+found[:1]):
                    matching[i] = old[j]
                assert efx(matching)
                stats['rotations'] += 1
        assert efx(matching)
    return insert


def scheduled(start, step, t, through):
    # Number of purchases before t or through t, including the first at start.
    if through:
        return max(0, 1 + (t-start)//step)
    return max(0, -((start-t)//step))


def attempt(rng, stats):
    n = rng.randrange(2, 8)
    # Force exactly one buyer of b and one buyer of c to tie for the
    # marginal token. Fill in the other buyers independently.
    E = F(rng.randrange(21, 95), 10)
    D = F(rng.randint(11, int(10*E)), 10)
    rho = [F(rng.randint(1, int(10*E)-1), 10),
           E+F(rng.randint(1, 50), 10)]
    alpha = [D, D*rho[1]/E]
    for _ in range(n-2):
        r = F(rng.randint(1, 120), 10)
        a = F(rng.randint(-90, 150), 10)
        if r == E or a == D*max(F(1), r/E):
            return
        rho.append(r)
        alpha.append(a)
    cside = [r > E for r in rho]
    x = [int(a > D*max(F(1), r/E)) for a, r in zip(alpha, rho)]
    y = x.copy()
    x[0] = 1
    y[1] = 1
    assert sum(x) == sum(y)
    assert cside[1] and not cside[0]
    assert alpha[0] == alpha[1]*E/rho[1] == D

    def times(tokens, side, q):
        return sorted(D*t + (E if side else 1)*i
                      for t, is_c in zip(tokens, cside) if is_c == side
                      for i in range(q))

    # Choose the next unfilled c purchase t in the first world.
    t = E*rng.randint(1, 6)
    high = [scheduled(D*tok, E, t, True) if is_c else 0
            for tok, is_c in zip(x, cside)]
    high[1] -= 1
    nc = sum(high)
    low = [scheduled(D*tok, 1, t, True) if not is_c else 0
           for tok, is_c in zip(x, cside)]
    nb = sum(low)+rng.randint(1, max(1, (D.numerator-1)//D.denominator))
    if nc <= 0:
        return
    qtime = times(y, True, nc)[nc-1]
    if sum(scheduled(D*tok, 1, qtime, False)
           for tok, is_c in zip(y, cside) if not is_c) <= nb:
        return
    assert times(x, True, nc+1)[nc] == t
    assert times(x, False, nb)[nb-1] > t
    assert qtime > times(y, False, nb+1)[nb]
    assert 0 < nb-sum(low) < E
    stats['exchanges'] += 1
    stats['negative bonus cases'] += min(alpha) < 0
    stats['multiple leftovers'] += nb-sum(low) >= 2
    run = bound(alpha, rho, x, E, D, high, low)
    run(nb-sum(low), stats)
    assert sum(low) == nb and sum(high) == nc


if __name__ == '__main__':
    rng = Random(20270101)
    stats = Counter()
    for _ in range(2500):
        attempt(rng, stats)
    print(dict(stats))
    assert stats['exchanges'] >= 300 and stats['negative bonus cases'] >= 50
    assert stats['multiple leftovers'] > 0
