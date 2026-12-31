"""Second exact computation, using subtraction on forbidden positions."""
from functools import lru_cache
from fractions import Fraction
from math import factorial


@lru_cache(None)
def count(active):
    # active contains (misses, unconfirmed copies) pairs for active labels.
    # An exhausted label imposes no remaining restriction on an unknown slot.
    if not active:
        return 1
    f, r = active[-1]
    if f == 0:
        return factorial(sum(x[1] for x in active)) // 2**active.count((0,2))
    other = active[:-1]
    # Lift the last prohibition, then subtract every word in which that
    # position actually carries the formerly forbidden label.
    unrestricted = tuple(sorted(other+((f-1,r),)))
    violation = tuple(sorted(other+((f-1,1),))) if r == 2 else other
    return count(unrestricted) - count(violation)


def solve(n):
    @lru_cache(None)
    def maximum(state, past):
        if past == 2*n:
            return 0
        total = count(state)
        if not total:
            return 0
        # A redundant guess can be replaced by guessing any active label,
        # ignoring the feedback, and retaining the previous continuation.
        opts = []
        for f, r in set(state):
            i = state.index((f,r))
            rest = state[:i]+state[i+1:]
            miss = tuple(sorted(rest+((f+1,r),)))
            hit = tuple(sorted(rest+((f,1),))) if r == 2 else rest
            successes = total-count(miss)
            if successes != count(hit) or not 0 <= successes <= total:
                raise ValueError('Partition failure')
            opts.append(successes + maximum(hit,past+1) + maximum(miss,past+1))
        return max(opts)

    root = ((0,2),)*n
    answer = Fraction(maximum(root,0),count(root))
    print('n', n, 'total', maximum(root,0), 'words',count(root), 'optimum',answer)
    maximum.cache_clear()
    return answer


if __name__ == '__main__':
    for n in range(1,12):
        result = solve(n)
    if result != Fraction(137912544707079557,45735706696680000):
        raise ValueError('Optimum mismatch')
