import sympy as s
from itertools import product
p=s.Matrix([s.Rational(3,20),-s.Rational(1,30),s.Rational(7,90)])
d=s.Matrix([s.Rational(1,10),0,0]); m=s.Rational(7,3); a=s.Rational(2,9)
z=s.zeros(3,1)
def y(q,b):return a+m+(q-m*b).dot(q-m*b)/(2*m)
D=y(p+d,z)-y(p,z)
for h in [s.Rational(1,k) for k in range(20,45)]:
    bs=[h*s.eye(3)[:,j] for j in range(3)]
    A=s.Matrix([list(d)+[-D]]+[list(-b)+[b.dot(b)/2] for b in bs])
    T=s.Matrix([-d.dot(d)/2]+[y(p,b)-y(p,z) for b in bs])
    assert A*p.col_join(s.Matrix([m]))==T
    assert A.det()!=0 and A.inv()*T==p.col_join(s.Matrix([m]))
    assert all(y(p+d,b)-y(p,b)==D-b.dot(d) for b in bs)
# Exact planar circle with center (1,0,0), all relative to a reference point on circle.
bs=[s.Matrix([1+(1-t*t)/(1+t*t),2*t/(1+t*t),0]) for t in map(s.Rational,[0,1,2,3,4])]
assert all(b.dot(b)/2==b[0] for b in bs)
assert s.Matrix([list(-b)+[b.dot(b)/2] for b in bs]).rank()==2
print("25 exact boosted reconstructions and planar-circle rank obstruction.")
