"""Small-board strategy check by enumeration of all possible transversals."""
from itertools import permutations, product


def check(n):
    board = set(product(range(n), repeat=2))
    matchings = [frozenset(enumerate(p)) for p in permutations(range(n))]
    visits = [0] * (n + 1)

    def visit(A, B, candidates, reserved=None):
        t = len(A)
        visits[t] += 1
        # A can afford to waste at most one cell. Drop a branch only if
        # no target remains, or if B has won on an earlier ply.
        targets = [M for M in candidates if not (M & B) and len(A - M) <= 1]
        if not targets:
            return
        assert all(M - A for M in targets), (A, B)
        free = board - A - B
        if t == n:
            threats = set().union(*(M - A for M in targets))
            if len(threats) > 1:
                assert any(B <= M and not (M & A) for M in matchings), (A, B)
                return  # B wins immediately.
            assert len(threats) == 1 and threats <= free
            return  # B claims the unique winning cell.
        rows = {r for r, c in A}
        cols = {c for r, c in A}
        reply = min(free)
        if len(rows) == len(cols) == t:
            if t <= n - 3:
                reply = min((i, j) for i, j in free
                            if all(i != r and j != c for r, c in B))
            else:
                corner = {(i, j) for i, j in board if i not in rows and j not in cols}
                if not (corner & B):
                    reply = min(corner)
        elif max(len(rows), len(cols)) == t:
            transpose = len(rows) == t

            def flip(cell):
                return cell[::-1] if transpose else cell

            X, Y, F = (set(map(flip, S)) for S in (A, B, free))
            used = {c for r, c in X}
            if reserved is not None or t <= n - 2:
                C = set(range(n)) - {c for r, c in Y}
                R = set(range(n)) - {r for r, c in Y}
                if reserved is None:
                    reserved = min(C & used)
                bad = {r for r, c in X if c == reserved} & R
                reply = flip(min((r, c) for r in (bad or R) for c in C
                                 if c != reserved and (r, c) in F))
            else:
                a, b = sorted(set(range(n)) - {r for r, c in X})
                d, = set(range(n)) - used
                pair = {j for i, j in X if sum(r == i for r, c in X) == 2}
                r, c = min((i, j) for i, j in Y
                           if i in (a, b) and j in pair | {d})
                target = (a + b - r, d) if c == d else (r, d)
                if target in F:
                    reply = flip(target)
        assert reply in free
        new_B = B | {reply}
        for cell in free - {reply}:
            visit(A | {cell}, new_B, targets, reserved)

    visit({(0, 0)}, set(), matchings)
    print("order", n, "positions after each A move through n:", visits[1:])


for order in (4, 5):
    check(order)
