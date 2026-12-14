"""Exact board, rook counts and Laguerre inequality certificate."""
from fractions import Fraction as F
from itertools import combinations

outer = [12,12,8,6,6,6,6,2,2,2,2]
inner = [2,2,2]+[0]*8
board = [set(range(a+1,b+1)) for a,b in zip(inner,outer)]
goal = ((False,True,True),(True,True,True),(True,True,False))

def prefixes():
    prev = [[1]+[0]*11 for j in range(14)]
    for row in board:
        curr = [r[:] for r in prev]
        for j in range(1,13):
            for c in row:
                if c >= j:
                    for k in range(1,12):
                        curr[j][k] += prev[c+1][k-1]
        yield curr[1]
        prev = curr

if __name__ == "__main__":
    count = 0
    for rows in combinations(board,3):
        for cols in combinations(range(1,13),3):
            assert tuple(tuple(c in row for c in cols) for row in rows) != goal
            count += 1
    print("Subboards checked:",count)
    p = list(prefixes())[-1]
    direct = []
    for k in range(12):
        # The chosen row and column sets force the unique decreasing pairing.
        cols = list(combinations(range(12,0,-1),k))
        direct.append(sum(all(c in row for row,c in zip(rows,cs))
                          for rows in combinations(board,k) for cs in cols))
    assert p == direct == [1,58,1075,8212,28657,48316,40068,15836,2538,96,0,0]
    print("Row recurrence and direct enumeration:",p)
    vals = []
    for _ in range(3):
        vals.append(sum(t*F(-3,2)**i for i,t in enumerate(p)))
        p = [i*t for i,t in enumerate(p)][1:]
    value, slope, second = vals
    diff = slope*slope-value*second
    assert diff == F(-21991921,256) < 0
    print("P, P', P'' and Laguerre difference at -3/2:",*vals,diff)
