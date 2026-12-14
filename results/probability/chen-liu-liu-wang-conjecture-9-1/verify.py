"""Rational bounds used for the strict-density counterexample."""
from fractions import Fraction as Q

shrink = Q(1, 100)*Q(1, 4)
lo, hi = Q(1, 20), Q(9, 20)
end = Q(3, 2)
p = sum(max(0, min(end, j+hi)-(j+lo)) for j in (0, 1))/end
assert p == Q(8, 15) and 2*p-1 == Q(1, 15)
gap = min(2*lo, 1-2*hi)-3*shrink
assert gap == Q(37, 400) > 3*shrink
extra = Q(1, 100)
assert gap-extra > 3*shrink+extra
for b in (0, 1):
    for i in range(401):
        u = Q(i, 400)
        v = (1-u+b)/2
        S = u-u*(1-u)/100+2*(v-v*(1-v)/100)
        assert 0 <= 1+b-S <= 3*shrink
print("Simultaneous event probability at least", 2*p-1)
print("Original distance at most", 3*shrink, "versus averaged distance above", gap)
print("With extra marginals:", 3*shrink+extra, "versus", gap-extra)
