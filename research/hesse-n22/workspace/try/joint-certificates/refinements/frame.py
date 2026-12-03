"""Rational data defining two qubit refinements on overlapping qutrit planes."""
from fractions import Fraction as F

PAIRS = ((0,1),(1,2))
x,y=F(1,8),F(1,10)
den=1+x*x+y*y
AMPLITUDES=((F(16,65),2*x/den),(2*y/den,F(20,101)))
REMAINDER=(F(63,65),(1-x*x-y*y)/den,F(99,101))

def mul(z,w):
    a,b=z; c,d=w
    return a*c-b*d, a*d+b*c

def conj(z):
    return z[0],-z[1]

def dot(a,b):
    return tuple(map(sum,zip(*(mul(z,w) for z,w in zip(a,b)))))

def rest_rays():
    n=5
    rows=[[(F(i==j),F(0)) for j in range(n)] for i in range(3)]
    for t in range(1,4):
        v=[((j*j+t*j+t*t)%7-3,(j*j*j+2*t*j+t)%11-5) for j in range(n)]
        scale=sum(a*a+b*b for a,b in v)
        for i,row in enumerate(rows):
            z=dot(row,v)
            update=[mul(z,conj(w)) for w in v]
            rows[i]=[(a-2*c/scale,b-2*d/scale) for (a,b),(c,d) in zip(row,update)]
    for i in range(3):
        for j in range(3):
            assert dot(rows[i],list(map(conj,rows[j])))==(int(i==j),0)
    return [[(REMAINDER[i]*rows[i][j][0],REMAINDER[i]*rows[i][j][1])
             for i in range(3)] for j in range(n)]
