"""Check the finite packing inequalities in empirical.md on exact digit prefixes.

All estimates on the infinite tail use an interval enclosing every continuation.
This tests the finite argument, not the limiting entropy claim or termination.
"""
from collections import defaultdict
from fractions import Fraction


def dirichlet(a,b,K):
    """Last convergent with denominator at most K, for a/b."""
    h0,h,k0,k = 0,1,1,0
    while b:
        d,r = divmod(a,b)
        if d*k+k0 > K:
            break
        h0,h,k0,k = h,d*h+h0,k,d*k+k0
        a,b = b,r
    return Fraction(h,k)


def check(n, K, R):
    m = R.bit_length() - 1
    length = 3*m + 8
    denominator = 1 << length
    r = [0]*n + [n]
    digits = [0]*(n+1)
    for k in range(n+1, K+length+1):
        bit, remainder = divmod(2*r[-1], k)
        assert bit in (0, 1) and 0 < remainder < k
        digits.append(bit)
        r.append(remainder)
    word = 0
    for bit in digits[K+1:]:
        word = word*2+bit
    cells = defaultdict(set)
    labels = defaultdict(set)
    positions = defaultdict(int)
    fractions = defaultdict(set)
    multiplicity = defaultdict(int)
    for k in range(K, n-1, -1):
        A = dirichlet(2*word+1, 2*denominator, R)
        u, q = A.numerator, A.denominator
        # Both endpoints of the interval obey the Dirichlet estimate.
        assert R*max(abs(t*q-u*denominator) for t in (word, word+1)) <= denominator
        cell = word >> (length-m)
        weighted = sum(i*digits[k+i]*(1 << (m-i)) for i in range(1, m+1))
        z = q*r[k]-k*u
        error = (z - m*u)*(1 << m) - q*(weighted-m*cell)
        assert abs(error) <= 6*(1 << m)
        cells[A].add(cell)
        labels[A, cell].add(z)
        positions[A] += 1
        Q = 1 << (q.bit_length()-1)
        j = 2*(Q.bit_length()-1)
        key = (Q, word >> (length-j))
        fractions[key].add(A)
        multiplicity[key] += 1
        word = (word >> 1) | (digits[k] << (length-1))
    assert max(map(len, cells.values())) <= 4
    assert max(map(len, labels.values())) <= 13
    assert all(t*A.denominator <= 52*(K+A.denominator) for A,t in positions.items())
    assert max(map(len, fractions.values())) <= 13
    assert all(t*Q <= 1352*K for (Q,_),t in multiplicity.items())
    print('PASS', n, K, R, K-n+1, 'positions,', len(positions), 'fractions')


if __name__ == '__main__':
    for n,K in [(56,4096),(1241,8191),(3817,65536),(5325,100003)]:
        check(n,K,K)
        check(n,K,2*K)
