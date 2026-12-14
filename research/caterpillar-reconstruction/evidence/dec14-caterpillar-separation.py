"""Exact checks for dec14-caterpillar-separation.md. Python 3, assertions enabled."""
from collections import Counter
from itertools import combinations,product
from fractions import Fraction
from math import comb
def path(m):
    if m==0:
        yield ()
    else:
        for u in path(m-1):
            for j in range(4):
                if not u or j!=u[-1]:yield u+(j,)
def sub(m):
    return [I for n in range(m+1) for I in combinations(range(m),n) if all(i+1<j for i,j in zip(I,I[1:]))]
def sums(b,I):
    return sum(b[i] for i in I)
def D(m):
    R=8*3**(m-1)
    return R*(15*m+8*R)
def near(b,tol):
    m=len(b);f={}
    for I in sub(m):
        t=sums(b,I)
        for x,a in f.items():
            if abs(t-x)<=tol and a!=len(I):return False
        f[t]=len(I)
    return True
def census():
    checks=examples=decoded=obstructed=0
    for m in range(2,9):
        d=D(m);k=9*d; I=sub(m)
        for U in range(m, m+9):
            assert Fraction(comb(U-2,m-2),comb(U-1,m-1))==Fraction(m-1,U-1)
            checks+=1
        for w in ([1]*m, [3**i for i in range(m)], [1+(m+1)*(i%3) for i in range(m)]):
            b=tuple(k*j+i+1 for i,j in enumerate(w))
            assert near(b,4*d)
            db={sums(b,J):len(J) for J in I}
            examples+=1
            for rival in (b,b[::-1],tuple(x+(-1)**i for i,x in enumerate(b))):
                F={J:next(v for t,v in db.items() if abs(t-sums(rival,J))<=2*d) for J in I}
                assert F[()]==0
                for J in I:
                    for u in range(len(J)+1):
                        for A in combinations(J,u):
                            B=tuple(i for i in J if i not in A)
                            assert F[J]==F[A]+F[B]
                zero=0
                for X in path(m):
                    masks=[tuple(i for i,x in enumerate(X) if x==c) for c in range(4)]
                    assert [F[J] for J in masks]==[X.count(c) for c in range(4)]
                    zero+=F[masks[0]]==0
                    decoded+=1
                assert zero==3*2**(m-1)
        if m>=3:
            for v in product(range(m+1),repeat=2):
                if sum(v)!=2 or not 0 in v:continue
                a=v+(1,)*(m-2)
                assert sum(all(x!=0 or a[i]==0 for i,x in enumerate(X))for X in path(m))>3*2**(m-1)
                obstructed+=1
        assert 8*d+1 < 1000*9**m+1000*m*3**m
    print(checks,examples,decoded,obstructed)
if __name__=="__main__":census()
