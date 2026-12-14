"""Rational bounds for the trial in the paper. No quadrature or discretization."""

from fractions import Fraction as Q

# g(E)=(1-c E)exp(-E). Remove the common positive normalization
# Gamma(3/2)/(2*pi) from the real flux.
c = Q(4, 5)
f0 = 1 - c
h0 = 1 - Q(3, 2) * c
df = 1 + 2 * c
dh = Q(3, 2) + Q(15, 4) * c
radius = Q(1, 1000)
error = radius * (df * abs(h0) + dh * abs(f0)) + radius**2 * df * dh
gap_upper = f0 * h0 + error
assert gap_upper < -Q(3, 100)
R = 10000
assert (1 + c) * (1 + Q(3, 2) * c) < 4
# Two tails, each with integral at most (8/3)R^(-3/2).
tail_upper = Q(16, 3 * 100**3)
assert 100 * 100 == R
outside_upper = 2 * radius * gap_upper + tail_upper
assert outside_upper < 0
scale = 10**7
assert Q(R, scale) <= radius
print("Scaled flux pointwise upper bound on the central gap:", gap_upper)
print("Integrated upper bound on gap plus both tails:", outside_upper)
print("Time dilation for negative flux on both selected intervals:", scale)
