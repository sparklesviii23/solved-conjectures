"""Rational comparisons for the seven-ray directional obstruction."""
from fractions import Fraction as F
from itertools import permutations
if not __debug__:raise RuntimeError('Assertions required')
x=F(4,13);r=F(3,4);b=1-r
# one apex plus two groups of three
assert F(1,9)+2*3*F(13,27)*x==3*F(13,27)*(1-x)==1
# T lies above 7.75, hence alpha < 5/72 < 1/14
assert F(31,4)*F(7,4)**2<24<F(194,25)*F(44,25)**2
assert F(5,72)<F(1,14)
s=F(3,5)
assert 1-3*x*(1-x)>s*s
assert r*(1+s)/2>b and r>2*b
assert b*(r*s-b)/(r*(1+s)/2-b)==F(1,7)
assert b>F(1,7)
def det(M,n):
    t=0
    for p in permutations(range(n)):
        u=1
        for i,j in enumerate(p):
            u*=M[i][j]
            for k in range(i):
                if p[k]>j:u=-u
        t+=u
    return t
def margins(M):
    q=[det(M,n) for n in range(1,4)]
    assert min(q)>0
    print('leading minors',q)
def scale(M,k):return [list(map(lambda x:x*k,row)) for row in M]
def minus(A,H,t):
    return [[a-b-(t if i==j else 0) for j,(a,b) in enumerate(zip(r,s))] for i,(r,s) in enumerate(zip(A,H))]
H=scale([[-547,-94,-94],[-94,0,23],[-94,23,0]],F(1,1000))
A=scale([[0,0,0],[0,5,0],[0,0,5]],F(1,6))
B=scale([[27,-18,0],[-18,12,0],[0,0,13]],F(1,52))
margins(minus(A,H,F(49,100)))
margins(minus(B,H,F(16,100)))
assert F(-547+490+2*160,1000)>F(11,42)
# Anchor a column at the first ray of group 2. Optimize a group-1 pair.
m=r*(1-x)**2+b*x+r*x
assert (m-F(17,100))**2<3*r*r*x*(1-x)**2
assert F(17,100)<(9-F(194,25))/6
print('one-column obstruction and total-cost escape verified')
print('PASS')
