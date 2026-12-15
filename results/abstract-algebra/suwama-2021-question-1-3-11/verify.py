"""Check which entries occur in the lowest surviving trace coefficients."""

for n in range(2, 101):
    d = 2 * n - 3
    A = {(1, 1): (0, 0, 1), (n, n): (0, 0, 1)}  # omit diagonal signs
    for i in range(2, n + 1):
        for pos, k in [((1, i), i - 2), ((i, 1), n + i - 3)]:
            A[pos] = (d - k, k, 0)
    trace = {}
    for (i, j), (x, y, z) in A.items():
        if z:
            continue
        assert min(x, y) >= 0 and x + y == d
        trace.setdefault((x, y), []).append((j, i))
    assert set(trace) == {(d - k, k) for k in range(d + 1)}
    assert all(len(term) == 1 for term in trace.values())
    forced = {term[0] for term in trace.values()}
    assert len(forced) == 2 * n - 2
    for i in range(2, n + 1):
        assert {(1, i), (i, 1)} <= forced
    assert sum(A[1, 1]) < 2
print("Sizes 2 through 100. Every coefficient isolates one factor entry.")
