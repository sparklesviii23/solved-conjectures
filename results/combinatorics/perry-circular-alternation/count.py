"""Contract consecutive forbidden pairs and apply inclusion-exclusion."""
from collections import Counter
from math import factorial as f

def count(n):
    if n == 1:                       # A circle on two labels has just one pair.
        return 0
    size = 2*n
    parts = [Counter() for _ in range(size+1)]
    parts[0][0,0] = 1
    for s in range(size):
        for (u,e),c in parts[s].items():
            for length in range(1, size-s+1):
                odd = length%2
                weight = -1 if not odd else 1 if length == 1 else 2
                parts[s+length][u+odd,e+1-odd] += c*weight
    a = 0
    for (u,e),weight in parts[size].items():
        if not u:
            cyclic = 2*f(e-1)
        else:
            assert u%2 == 0
            cyclic = f(u//2)*f(u//2-1)*f(u+e-1)//f(u-1)
        a += weight*cyclic
    return n*a

if __name__ == '__main__':
    for n in range(1, 21):
        print(n, count(n))
