"""Replay the three- and four-edge witnesses and the odd-size family."""
from itertools import product

DIR = dict(N=(-1,0), NE=(-1,1), E=(0,1), SE=(1,1),
           S=(1,0), SW=(1,-1), W=(0,-1), NW=(-1,-1))


def graph(board):
    n = len(board)
    arcs = set()
    for i, j in product(range(n), repeat=2):
        dy, dx = DIR[board[i][j]]
        for k in range(1,n):
            u,v = i+k*dy,j+k*dx
            if 0 <= u < n and 0 <= v < n:
                arcs.add(((i,j),(u,v)))
    return arcs


def check(A, B, a, b, count=None, strong=False):
    n = len(A)
    root, center = (0,0), (n//2,n//2)
    assert a != b and all(x not in (root,center) for x in (a,b))
    def swap(x):
        return b if x==a else a if x==b else x
    def transpose(x):
        return x[::-1]
    EA, EB = graph(A), graph(B)
    assert (root,center) in EA and (root,center) in EB
    assert {(swap(u),swap(v)) for u,v in EA} == EB
    assert EA != EB and {(transpose(u),transpose(v)) for u,v in EA} != EB
    if count is not None:
        assert len(EA) == len(EB) == count
    if strong:
        deg = lambda E,u: sum(x==u for x,_ in E)
        assert deg(EB,b)==1 and deg(EA,b)==deg(EA,transpose(b))==0
    print(f'{n}x{n}: {len(EA)} arcs; rooted isomorphism and move obstruction checked')


if __name__ == '__main__':
    A = [['SE','N','N'],['W','N','E'],['S','S','S']]
    B = [['SE','N','N'],['W','NE','E'],['S','S','S']]
    check(A,B,(0,1),(0,2),3)
    A = [['SE','E','N'],['W','W','E'],['S','S','S']]
    B = [['SE','N','N'],['W','W','N'],['S','S','S']]
    check(A,B,(0,1),(1,2),4,True)
    for n in (3,5,7,9,21):
        a,b = (0,n-2),(1,n-1)
        A = [['S']*n for _ in range(n)]
        A[0][0],A[0][-1],A[0][-2],A[1][-1] = 'SE','N','E','E'
        B = [row[:] for row in A]
        B[0][-2],B[1][-1] = 'N','N'
        check(A,B,a,b,strong=True)
