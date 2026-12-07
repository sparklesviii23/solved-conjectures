"""Exact frontier certificate for Hochberg, arXiv:1403.6730."""
from exact_gaps import TABLES, gaps

def verify(w, first, period, start, bound, size):
    # A T has three of the four orthogonal neighbors of its center.
    dirs = [(1,0), (-1,0), (0,1), (0,-1)]
    placements = [set() for _ in range(w)]
    for omitted in dirs:
        shape = [(0,0)] + [d for d in dirs if d != omitted]
        cx, cy = min(shape)  # order by column, then row
        shape = [(x-cx, y-cy) for x,y in shape]
        for r in range(w):
            if all(0 <= r+y < w for x,y in shape):
                placements[r].add(sum(1 << (x*w+y) for x,y in shape))
    F, zeros = {0:0}, [0]
    for n in range(1, start+period+1):
        for row in range(w):
            nxt = {}
            def put(mask, cost):
                if mask not in nxt or cost < nxt[mask]:
                    nxt[mask] = cost
            for mask, cost in F.items():
                if mask & 1:
                    put(mask >> 1, cost)
                else:
                    put(mask >> 1, cost+1)
                    for tile in placements[row]:
                        if not mask & tile:
                            put((mask | tile) >> 1, cost)
            F = nxt
        zeros.append(F[0])
        if n == start:
            snapshot = F
    assert len(F) == size
    assert F == {mask:cost+1 for mask,cost in snapshot.items()}
    excess = [zeros[n] - n//period for n in range(first, len(zeros))]
    assert max(excess) == bound
    hits = [n for n in range(first,len(zeros)) if zeros[n]-n//period == bound]
    print(f'width {w}: F[{start+period}]=F[{start}]+1 on {size} states;'
          f' max excess {bound}; first attained at n={hits[0]}')
    p, s, prefix, word = TABLES[w]
    assert p == period and 0 < s <= start
    assert len(prefix) == s and len(word) == p
    assert s + p - 1 < len(zeros)
    assert all(gaps(w, n) == m for n, m in enumerate(zeros))
    assert zeros[s - 1 + p] != zeros[s - 1] + 1
    assert all(any(word[i] != word[(i+q) % p] for i in range(p))
               for q in range(1, p))
    print(f'  exact table: least eventual period p={p}, earliest onset s={s}')
    return zeros

if __name__ == '__main__':
    verify(5,16,5,19,4,82)
    verify(7,11,7,25,4,568)
    m = verify(9,2,17,34,6,3880)
    assert m[14] == 6
    verify(11,2,35,52,7,26405)
