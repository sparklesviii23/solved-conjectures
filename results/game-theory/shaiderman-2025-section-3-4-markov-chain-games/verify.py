"""Exact bounds in the lower-bound game on two-state chains."""
from fractions import Fraction as Q

count = 0
for i in range(1, 21):
    for j in range(1, 21):
        a, b = Q(i, 20), Q(j, 20)
        lam = abs(1-a-b)
        if lam == 1:  # alternating periodic chain
            continue
        pi = (b/(a+b), a/(a+b))
        maximum = max(pi)
        tau = 1
        while maximum*lam**tau > Q(1, 4):
            tau += 1
        assert maximum*lam**(tau-1) > Q(1, 4)
        law = (1, 0) if pi[1] >= pi[0] else (0, 1)
        for t in range(tau+1):
            gap = max(sum(law[k]-pi[k] for k in range(2) if mask >> k & 1)
                      for mask in range(4))
            assert gap == maximum*lam**t
            law = ((1-a)*law[0]+b*law[1], a*law[0]+(1-b)*law[1])
        for h in (2, 5, 10, 100, 1000):
            delta = 1-Q(1, h)
            error = (1-delta)*maximum/(2*(1-delta*lam))
            assert (1-delta**tau)/8 <= error <= min(1, 4*(1-delta)*tau)
            count += 1
print("Two-state kernel and discount pairs:", count)
