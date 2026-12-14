"""Integer coefficient checks for the commuting contraction estimate."""
from math import comb

last_peak = 1
for m in range(257):
    coeffs = [comb(m, i) for i in range(m+1)]
    padded = [0] + coeffs + [0]
    diff = [a-b for a, b in zip(padded, padded[1:])]
    assert sum(diff) == 0
    assert sum(map(abs, diff)) == 2*comb(m, m//2)
    if m:
        assert max(coeffs) <= 2*last_peak
    last_peak = max(coeffs)
print("Binomial coefficient variation verified for exponents 0 through 256.")
