"""Exact rational replay of derivative matching and signed reconstruction."""
from fractions import Fraction as F
import sympy as S
for a,b,w,A,B,D in [(F(2),F(3),F(-1,4),F(1,2),F(1,6),F(4)),
                    (F(-7,2),F(9,7),F(5,7),F(-3,5),F(4,9),F(5))]:
    assert D-abs(w)>abs(A)+abs(B)
    cases=[]
    for t in [F(1,5),F(1,3),F(1,2),F(2,3)]:
        s,c=2*t/(1+t*t),(1-t*t)/(1+t*t)
        y=a+b*c
        q=lambda d:-b*s*(w+d+A*s+B*c)
        p,m=q(D),q(-D)
        h=(p-m)**2/(4*D**2)+y**2
        cases.append((y,p,m,h))
    y1,p1,m1,h1=cases[0]
    y2,p2,m2,h2=cases[1]
    a1=(h2-h1)/(2*(y2-y1))
    assert a1==a and h1-2*a1*y1+a1*a1==b*b
    rows=[];rhs=[]
    for y,p,m,_ in cases[:3]:
        s=-(p-m)/(2*D*b)
        c=(y-a1)/b
        rows.append([1,s,c]);rhs.append(p/(-b*s)-D)
    assert S.Matrix(rows).inv()*S.Matrix(rhs)==S.Matrix([w,A,B])
print('Both exact readout and signed-rate reconstructions pass.')
