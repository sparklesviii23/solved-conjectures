from fractions import Fraction as F
from itertools import combinations

candidates = [F(3, 4), F(4, 5), F(41, 50)]
d, J, T = min(candidates), F(100), F(10000)
gains = [(F(28, 1000)/s**2 - F(1, 1000)/(1-s)**2)/F(1, 100) for s in candidates]
assert all(1 < g < 4 for g in gains)
# Strict rational upper for pi and example absolute error.
eps = F(22, 7)*J/(2*d*T)
err = F(1, 100)
intervals = sorted((g*(1-eps)-err, g+err) for g in gains)
assert all(a[1] < b[0] for a, b in combinations(intervals, 2))
print('three pairwise disjoint exact rational gain intervals; noise radius 1/100')
