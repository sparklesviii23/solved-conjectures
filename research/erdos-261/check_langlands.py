"""Finite consistency checks for langlands.md, not a proof of rigidity."""
from math import gcd


def D(q):
    total = 0
    while q:
        bit = q & -q
        total += (bit.bit_length()-1)*bit
        q -= bit
    return total


def check():
    # Flip all subsets of the invisible indices at shifted positions.
    L, indices = 1, [0]
    for _ in range(3):
        P = 1 << L
        assert all((j << j) % P == 0 for j in indices)
        for h in range(P):
            J = P+h
            m = J+L
            H = h+17*P
            q = ((h+3) << J) + 1
            base = D(q)-H*q
            for mask in range(1 << len(indices)):
                r = q
                for i,j in enumerate(indices):
                    if mask >> i & 1:
                        r ^= 1 << (J+j)
                assert (D(r)-H*r-base) % (1 << m) == 0
        L, indices = P+L, [0]+[P+j for j in indices]

    # Leading-bit parity test for every pair of 9-bit witnesses.
    for q in range(512):
        for r in range(q):
            m = ((q-r) & -(q-r)).bit_length()-1
            H = 17 + m
            assert (D(q)-D(r)-H*(q-r)) % (2 << m) == 1 << m

    # Check the periodic expansion modulo 2^128 and nonintegral slope claim.
    mod = 1 << 128
    count = 0
    for d in range(3,202,2):
        ell = 1
        while pow(2,ell,d) != 1:
            ell += 1
        B = (1 << ell)-1
        for u in range(1,d):
            if gcd(u,d) != 1:
                continue
            A = u*B//d
            numerator = -d*D(A)+ell*(1 << ell)*u
            assert numerator % d != 0
            q = (-u*pow(d,-1,mod)) % mod
            assert (d*D(q)*B-numerator) % mod == 0
            count += 1
    print('PASS shifted flips, leading bits, and',count,'rational slopes')


if __name__ == '__main__':
    check()
