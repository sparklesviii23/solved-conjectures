"""Finite case in Section 1 and exact checks for both choices of sign."""
from check_exact import D


def small():
    found = []
    for m in range(1, 5):
        N = 1 << m
        for j in range(1, m+1):
            s = m+j-1
            for c, low in [(-2, 1), (0, 3), (0, -1)]:
                H = N+c
                if H-s < 2 or abs(low) >= 1 << j:
                    continue
                for w in range(1 << (m-1)):
                    z = low % (1 << j)
                    d = (w << j)+z
                    if H*d-D(d) == (2 << s)-2:
                        found.append((m, j, c, w, low))
    assert found == [(3, 2, -2, 2, 1), (3, 3, 0, 1, 3), (4, 2, -2, 1, 1)]


def checks(n, H, q):
    s = H-n
    d = (1 << s)-q
    assert H*q-D(q) == n << s
    count = 0
    for p in set(range(2, min(s, 22)+1)) | {s}:
        w, z = divmod(d, 1 << p)
        b = (1 << p)-z
        P = (2 << (s-p))-(H-p)*w+D(w)
        Dz, Db = D(z), D(b)
        for m in range(1, min(p, 18)):
            N = 1 << m
            c, L = H-N, 1 << (p-m)
            for A, T in [(L*P-z, Dz-c*z-2), (L*(P-H+p-2)+b, c*b-Db)]:
                assert A*N+T == 0
                assert (A-q) % L == 0
                assert abs(T)*H >= 1 << p
                assert abs(A)*H >= L
                count += 1
    return count


if __name__ == "__main__":
    small()
    total = 0
    for n in range(2, 1000):
        r, q = n, 0
        for H in range(n+1, n+1001):
            bit, r = divmod(2*r, H)
            q = 2*q+bit
            if r == 0:
                total += checks(n, H, q)
                break
    print("PASS small enumeration and", total, "signed cut checks")
