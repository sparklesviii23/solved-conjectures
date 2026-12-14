"""A three-player two-state example with controlled transitions."""
from itertools import product
from fractions import Fraction as Q
from math import prod


def expected(x, s, player, action=None):
    """Reward and probability of moving to state 1."""
    probs = list(x)
    if action is not None:
        probs[player] = Q(action)
    reward = p1 = Q(0)
    for a in product((0, 1), repeat=3):
        mass = prod(p if b else 1-p for p, b in zip(probs, a))
        reward += mass*(a[0] if player == 0 else int(a[player] == a[player-1]))
        p1 += mass*Q(s+sum(a), 4)
    return reward, p1


def free(x, gamma):
    result = set()
    for i in range(3):
        # Policies in the path are state independent. The reward vector
        # is constant, giving an explicit candidate value vector.
        V = [expected(x, s, i)[0]/(1-gamma) for s in (0, 1)]
        for s in (0, 1):
            adv = []
            for a in (0, 1):
                r, p = expected(x, s, i, a)
                adv.append(r+gamma*((1-p)*V[0]+p*V[1])-V[s])
            assert (1-x[i])*adv[0]+x[i]*adv[1] == 0
            if max(adv) > 0:
                result.add(i)
    return result


path = [(Q(0),)*3, (Q(3, 4), Q(0), Q(0)), (Q(3, 4), Q(3, 4), Q(0)), (Q(1),)*3]
for g in range(1, 20):
    available = [free(x, Q(g, 20)) for x in path]
    assert available == [{0}, {0, 1}, {0, 1, 2}, set()]
    for x, y, F in zip(path, path[1:], available):
        assert all(i in F or x[i] == y[i] for i in range(3))
print("Verified three changes and the terminal equilibrium at 19 discount factors.")
