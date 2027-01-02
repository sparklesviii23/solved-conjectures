"""Small exact checks for the two carry lists, including both endpoints."""
from fractions import Fraction


def run(J, c, target, M):
    C, g = [c], []
    for x, y in zip(J, J[1:]):
        gap = x-y
        assert 1 <= gap <= M
        z, rem = divmod(x+C[-1], 1 << gap)
        assert not rem and 1 <= z <= J[0]+1
        g.append(gap)
        C.append(z)
    assert C[-1] == target
    if M >= 8:
        assert all(2*min(g[i:i+4]) <= M+2 for i in range(len(g)-3))
    # Verify (4), the real bound, and the column subtraction with no rounding.
    count = 0
    for B in (1, 3, 5, 9):
        for r in range(B, len(g), max(1, len(g)//6)):
            D = [J[r-j]-J[r] for j in range(1, B+1)]
            X = J[0]
            V = [1] + [1 << ((d+2)//3*3-d) for d in D]
            coeff = [X] + [Fraction(X, 1 << ((d+2)//3*3)) for d in D]
            Z = J[r]-X + sum(Fraction(J[r-j]-X, 1 << d) for j,d in enumerate(D, 1))
            Z += Fraction(C[r-B], 1 << D[-1])
            assert Z+sum(u*v for u,v in zip(V, coeff)) == C[r+1] << g[r]
            if D[-1] >= M:
                assert abs(Z) <= 2*len(g)*M+1
                count += 1
    return count


def verify(n, selected):
    H = selected[-1]
    assert sum(i << (H-i) for i in selected) == n << (H-n)
    M = (2*H+1).bit_length()
    S = set(selected)
    omitted = [i for i in range(H-1, n, -1) if i not in S]
    c = run(selected[::-1]+[n], 0, n, M)
    c += run([H]+omitted+[n-1], 2, 1, M)
    return c


if __name__ == "__main__":
    total = verify(1, [3,6,8])
    words = 1
    for n in range(2, 151):
        selected, r = [], n
        for H in range(n+1, 5000):
            if 2*r >= H:
                selected.append(H)
            r = 2*r % H
            if r == 0:
                total += verify(n, selected)
                words += 1
                break
    for m in range(3, 300):
        H = (1 << m)-2
        total += verify(H-m+1, list(range(H-m+2,H+1)))
        words += 1
    print("PASS", words, "exact words in both conventions,", total, "long rows")
