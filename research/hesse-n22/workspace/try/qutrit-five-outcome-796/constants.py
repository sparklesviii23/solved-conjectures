"""Filter comparisons for the five-outcome theorem. Standard library only."""
from fractions import Fraction as Q
assert __debug__
def filterable(w,v,d):
    m=1/(1-d)
    c=(w-v)/(3*w)
    assert 0<d<1 and 0<c<1
    assert (1-c)**2*(m+1)**2<4*m*(1+c)**2
    print('PASS from',w,'to',v,'deleting norm <=',d,'condition <=',m)
W=Q('.796')
filterable(Q('.83'),W,Q('.37'))
for v,d in [('.79313','.1295'),('.794','.1093')]:
    filterable(W,Q(v),Q(d))
t=3+6*Q('.79313')
assert t>6 and t*(t-6)**2>24
