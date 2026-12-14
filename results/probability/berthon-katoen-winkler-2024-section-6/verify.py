"""A hard requirement to reach either sink, and a soft goal to reach win.

The start goes to lose or play with equal probabilities. The play state
can give up or try. In the first example a try succeeds or loops with
equal probabilities. In the second it succeeds for sure.
"""

from fractions import Fraction as F
from itertools import product


def instance(p):
    actions = {
        "start": [{"lose": F(1, 2), "play": F(1, 2)}],
        "play": [{"lose": F(1)}, {"win": p, "play": 1 - p}],
    }
    # Two deterministic policies for the reachability closure.
    endpoints = []
    for a in actions["play"]:
        success = a.get("win", 0) / (1 - a.get("play", 0))
        endpoints.append(success * F(1, 2))
    assert endpoints == [0, F(1, 2)]
    v = {"win": 1, "lose": 0, "play": 1, "start": max(endpoints)}
    eq = {
        x: [a for a in acts if sum(w * v[y] for y, w in a.items()) == v[x]]
        for x, acts in actions.items()
    }
    # Sure reachability attractor on the face.
    won = {"win", "lose"}
    while True:
        old = won.copy()
        for x, acts in eq.items():
            if any(all(y in old for y in a if a[y]) for a in acts):
                won.add(x)
        if old == won:
            break
    assert ("start" in won) == (p == 1)
    val = F(0)
    for k in range(1, 61):
        val = p + (1 - p) * val
        assert val / 2 == (1 - (1 - p) ** k) / 2
        assert (val / 2 == max(endpoints)) == ("start" in won)
    print("Success per try", p, "closure [0,1/2], maximum attained:", "start" in won)


instance(F(1, 2))
instance(F(1))
# Independently test the list monitor on short periodic words.
count = 0
for n in range(1, 7):
    for word in product(range(3), repeat=n):
        for mask in range(256):
            order = [0, 1, 2]
            outputs = []
            for x in word * 2:
                k = order.index(x) + 1
                subset = sum(1 << y for y in order[:k])
                outputs.append(2 * k - 1 + ((mask >> subset) & 1))
                order.remove(x)
                order.insert(0, x)
            inf = sum(1 << y for y in set(word))
            assert (max(outputs[-n:]) % 2 == 0) == bool(mask & (1 << inf))
            count += 1
print(count, "periodic-word and Muller-family tests.")
