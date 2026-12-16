# Replay: python3 -I code/forms864.py   -- reduced primitive forms of discriminant -864 and the ambiguous ones
from math import gcd
D = -864
red = []
for a in range(1, 40):
    for b in range(-a + 1, a + 1):
        if (b * b - D) % (4 * a): continue
        c = (b * b - D) // (4 * a)
        if c < a or (a == c and b < 0) or gcd(gcd(a, abs(b)), c) != 1: continue
        red.append((a, b, c))
amb = [f for f in red if f[1] == 0 or f[1] == f[0] or f[0] == f[2]]
print("class number", len(red), red)
print("ambiguous classes", len(amb), amb)
