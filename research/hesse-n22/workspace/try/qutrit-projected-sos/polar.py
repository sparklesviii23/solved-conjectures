"""Exact scalar inequalities for Polar.md."""
from fractions import Fraction as F
T=F(763,100)
a,b=F(167,1000),F(204,1000)
lo,hi=F(9,20),F(21,20)
c=((T-3)/2)**2-3
def f(x):return (x+c)**2/(4*T)
def line(x):return a+b*x
for x in [lo,hi]:
    assert f(x)<line(x)
    print('endpoint',x,'line surplus',line(x)-f(x))
assert 1-lo-f(lo)>0 and (1-lo-f(lo))**2>4*(lo/3)**3
assert line(hi)+hi-1>0 and (line(hi)+hi-1)**2>4*(hi/3)**3
r=F(1,9)
C=3*a+5*b;D=2*a+6*b
assert C>D*(F(1,3)+2*r)
gap=F(2,9)-(a+b-C*r+D*r*r)
assert gap>0
print('weighted determinant surplus',gap)
loss=3-T/3
assert loss==F(137,300)
assert loss*F(25,137)==F(1,12)
assert 1-loss/2==F(463,600)
print('total squared sine loss below',loss,'isotropic visibility',1-loss/2)
