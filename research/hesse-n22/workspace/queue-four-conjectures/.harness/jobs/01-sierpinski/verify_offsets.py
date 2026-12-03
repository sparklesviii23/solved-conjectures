"""Independently replay the fixed numerical witness without the search cache."""
from math import isqrt
from replay import direct

p = 6301
for prime in (p, 13, 97, 631, 421):
    assert all(prime % j for j in range(2, isqrt(prime)+1))
assert (13*97, 2*631, 3*421) == (1261, 1262, 1263)
for x in range(1261, 1264):
    assert not direct(p, x)
x, y, z = 1264, 419184, 104330496168
assert 5*x*y*z == p*(x*y+x*z+y*z)
print("Verified prime 6301, three exhaustive exclusions, and the offset-19 triple.")
