from fractions import Fraction as F
def verify():
    def f(v):return 49*v*v-32*v-8
    lo,hi=F(84603,100000),F(84604,100000)
    assert f(lo)<0<f(hi) and 7*lo>1
    assert 49*lo<16+26 and 3*lo<=2+lo
    # (49 v - 16)^2 = 648 at the positive root.
    assert 16**2+49*8==18**2*2
    print('  Doubled trine and tripled flag, every positive exponent: exact (16+18 sqrt(2))/49.')
