from check_exact import D


def ends(n, limit):
    live = {n}
    result = set()
    for s in range(1, limit+1):
        H = n+s
        live = {2*r-H*b for r in live for b in (0, 1)
                if 0 <= 2*r-H*b < H+2}
        if 0 in live:
            result.add(s)
            live.remove(0)
    return result


def check():
    count = hits = 0
    for m in range(16, 41):
        N = 1 << m
        W = min(1500, (1 << (m//2-1))-6*m)
        L = (4*(W+6*m)**2-1).bit_length()
        assert L <= m
        limit = 3*m-L-1
        rows = [(N-m-1, m-1, 1)]
        for j in range(1, m+1):
            if j << j == 3*N:
                rows.append((N-m-j+1, m+j-1, (1 << j)+3))
            if (j+2) << j == N:
                rows.append((N-m-j-1, m+j-1, (1 << j)+1))
        for n in range(N-W, N+W+1):
            expected = {s for start, s, d in rows if n == start}
            assert ends(n, limit) == expected
            count += 1
            hits += len(expected)
    print(count, "starts checked,", hits, "exact endings")
    for k in range(2, 13):
        for j, c, B in [(3 << k, 0, 3), ((1 << k)-2, -2, 1)]:
            m = j+k
            if m < 10:
                continue
            H = (1 << m)+c
            s = m+j-1
            q = (1 << s)-(1 << j)-B
            E = H*q-D(q)-((H-s) << s)
            M = 1 << min(j, m)
            assert E % M == 0 and abs(E) < M
    print("Both explicit families passed")


if __name__ == "__main__":
    check()
