"""Independent exact tests for the two deletion cutoffs."""
from fractions import Fraction as Q
assert __debug__
V=Q('.79313')
for w,a in [(Q('.796'),Q('.1295')),(Q('.83'),Q('.3868'))]:
    m=1/(1-a)
    c=(w-V)/(3*w)
    assert 0<c<1 and 0<a<1
    assert (1-c)**2*(m+1)**2<4*m*(1+c)**2
    print('PASS from',w,'to',V,'deleting norm <=',a,'condition <=',m)
