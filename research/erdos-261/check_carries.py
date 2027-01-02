"""Finite checks for carries.md. Run with assertions enabled."""
from check_exact import D
from check_modulus import ends


def carry_check(n, H, q, m, p):
    s, N = H-n, 1 << m
    d = (1 << s)-q
    w, z = divmod(d, 1 << p)
    E = H*q-D(q)-(n << s)
    assert E == (2 << s)-H*d+D(d)-2
    P = (2 << (s-p))-(H-p)*w+D(w)
    T = D(z)-(H-N)*z-2
    A = (P << (p-m))-z
    assert A % 2 and E == A*N+T
    C, T0 = divmod(T, N)
    assert (E == 0) == (T0 == 0 and A+C == 0)
    if E == 0:
        assert T % (2*N) == N
    if abs(E) < N:
        u = d % N
        assert (E == 0) == ((H-(D(u)-2)*pow(u, -1, N)) % N == 0)
    return A, T


def blocks(n, H, q, width):
    p, a = 0, 0
    while p < H-n:
        l = min(width, H-n-p)
        v = (q >> p) % (1 << l)
        a, rem = divmod(a+(H-p)*v-D(v), 1 << l)
        if rem:
            return False
        p += l
        assert 0 < a < H-p+2
    return a == n


if __name__ == "__main__":
    assert min(ends(5, 14)) == 9
    assert carry_check(5, 14, 395, 3, 7) == (11, -88)
    assert carry_check(17, 32, 29773, 5, 11) == (-243, 7776)
    count = exact = 0
    for n in range(2, 20):
        for s in range(1, 13):
            H = n+s
            m = (H-1).bit_length()
            for q in range(1, 1 << s, 2):
                count += 1
                ok = H*q-D(q) == n << s
                exact += ok
                for width in {1, m, s}:
                    assert blocks(n, H, q, width) == ok
                for p in range(m+1, s+1):
                    carry_check(n, H, q, m, p)
    print(count, "words checked,", exact, "exact")
    # Check longer exact examples, testing every allowed cut.
    count = 0
    for n in range(2, 50):
        r, q = n, 0
        for H in range(n+1, 2001):
            b, r = divmod(2*r, H)
            q = 2*q+b
            if r == 0:
                m = (H-1).bit_length()
                assert blocks(n, H, q, m)
                for p in range(m+1, H-n+1):
                    carry_check(n, H, q, m, p)
                    count += 1
                break
    print(count, "cuts checked on greedy solutions")
