"""Finite consistency checks for exact.md. Keep assertions enabled."""
from math import gcd


def D(q):
    return sum(i << i for i in range(q.bit_length()) if (q >> i) & 1)


def family():
    for t in range(1, 6):
        a = 5**t
        u = 1 + 4 * 5**(2*t-2)
        j, rem = divmod((1 << u)-2, a)
        assert not rem and j % 4 == 2 and pow(2, j, a) == a-1
        ell = D(a) * pow(2, -u-1, a) % a
        assert (pow(2, u+1, a)*ell-D(a)) % a == 0
        b = min(j, 10)
        m = 1 << b
        base = (D(a)-2)*pow(a, -1, m)-2*j*ell-u+1
        assert {(base-2*j*a*i) % m for i in range(m//4)} == set(range(2, m, 4))
        if t == 1:
            d = a*((1 << j)+1)
            for i in range(32):
                s = 2*j*(ell+i*a)+u-1
                H, rem = divmod((2 << s)-2+D(d), d)
                n, q = H-s, (1 << s)-d
                assert not rem and n >= 2 and 0 < q < 1 << s and q % 2
                assert H*q-D(q) == n << s
                assert n % m == (base-2*j*a*i) % m
                if not i:
                    assert (n, H, q) == (1651890, 1651918, 268435131)
    print("32 exact words and 5 parameter sets passed")


def lift(A, B, m):
    L = 1
    for p in range(2, m+1):
        L = L*p//gcd(L, p)
    v, P = L+3, 1
    for p in range(2, m+1):
        while L % (P*p) == 0:
            v = next(w for w in range(v, v+P*p, P)
                     if (A*pow(2, w, P*p)-w-B) % (P*p) == 0)
            P *= p
    assert P == L and v <= 2*L+2 and (A*pow(2, v, m)-v-B) % m == 0
    return v


def prescribed():
    count = 0
    for n in range(2, 102):
        R, prefix = n, 0
        seen = set()
        for K in range(n+1, n+101):
            bit = int(2*R > K)
            R, prefix = 2*R-K*bit, 2*prefix+bit
            for sign, A, B in [(1, K+2-R, K+2), (-1, R, K)]:
                if 2*A < K or sign in seen:
                    continue
                seen.add(sign)
                for M in range(1, 17):
                    v = lift(A, B, 2*M)
                    H = K+v
                    assert H % 2 == 0 and A*(1 << min(v, 64)) > v+B
                    if v <= 1000:
                        q = (prefix << v) + ((1 << v)-1 if sign == 1 else 1)
                        E = H*q-D(q)-(n << (H-n))
                        assert E*sign == (A << v)-v-B and E % (2*M) == 0
                        count += 1
            if len(seen) == 2:
                break
        assert len(seen) == 2
    print("3200 modular lifts passed,", count, "direct error checks")


if __name__ == "__main__":
    family()
    prescribed()
