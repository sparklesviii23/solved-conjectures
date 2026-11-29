from fractions import Fraction as Q
from math import comb
import sympy as s

for k in range(7):
    n=k+2
    w=[(-1)**(k+1-j)*comb(k+1,j) for j in range(n)]
    assert sum(map(abs,w))==2**(k+1) and w[-1]==1
    for l in range(k+1): assert sum(w[j]*j**l for j in range(n))==0
    # Rational phase lifts in turns. Integer winding at the last node.
    poly=lambda t:sum(Q(j+1,2*j+3)*t**j for j in range(k+1))
    a=[poly(j)+(j*j%5) for j in range(n)]
    assert sum(x*y for x,y in zip(a,w)).denominator==1
    z=Q(1,5); res=[(1 if a>0 else -1)*z/(2*sum(map(abs,w))) for a in w]
    assert 2*sum(x*y for x,y in zip(res,w))==z
    # Design: k+1 zero-boost times, plus symmetric e2 and an e3 boost.
    h=Q(1,7)
    boosts=([[0,0,0]]*(k+1))+[[0,h,0],[0,-h,0],[0,0,h]]
    rows=[list(-s.Matrix(b))+[sum(x*x for x in b)/s.Integer(2)] +
          [j**l for l in range(k+1)] for j,b in enumerate(boosts)]
    for D in [Q(0),Q(1,7),-Q(7,11)]:
        ref=[Q(1,50),0,0,-D]+[0]*(k+1)
        assert s.Matrix([ref]+rows).rank()==k+5
print("Exact calibration-drift checks: degrees 0–6, 21 rank tests, phase wraps and sharp error split.")
