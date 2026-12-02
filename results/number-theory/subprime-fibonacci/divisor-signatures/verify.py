from itertools import product

ALPHABET = (1, 2, 3, 5)
PRIMES = (2, 3, 5, 7)
IDENTITY = (1, 0, 0, 1)

def mul(a, b, p):
    return tuple(x % p for x in (
        a[0]*b[0]+a[1]*b[2], a[0]*b[1]+a[1]*b[3],
        a[2]*b[0]+a[3]*b[2], a[2]*b[1]+a[3]*b[3]))

def matrix(word, prime):
    z = IDENTITY
    for d in word:
        z = mul(z, (-1, d, 1, 0), prime)
    return z

checks = zero = 0
for n in range(1, 7):
    for w in product(ALPHABET, repeat=n):
        for p in PRIMES:
            cut = [i for i, d in enumerate(w) if d % p == 0]
            direct = matrix(w, p) == (0, 0, 0, 0)
            pred = any((q[1]-q[0]) % p == 0
                       for i, j in zip(cut, cut[1:])
                       for q in (matrix(w[i+1:j], p),))
            assert direct == pred
            if p == 2:
                assert pred == any((j-i-1) % 3 == 1 for i, j in zip(cut, cut[1:]))
            checks += 1
            zero += direct
assert (checks, zero) == (21840, 1864)
print(f"{checks} exact word-prime checks; {zero} zero products")
