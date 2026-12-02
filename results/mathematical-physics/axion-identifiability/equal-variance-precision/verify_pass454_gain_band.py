from fractions import Fraction as F
# r=0, 1, 2: choose N=q^(2+4r), K=q. Squared bias has the same power as variance.
for r in range(3):
    for q in range(2, 20):
        N, K = q**(2+4*r), q
        assert F(1,K**(1+2*r))**2 == F(1,N)
# Independent count-rate variance for exposure halves and a=2.
N, a, r0, rb = 100, 2, F(4), F(3)
v = 4*(F(N,2)*r0+F(N,2)*rb)/(N*a)**2
assert v == F(7,200) and v <= 4*r0/(N*a*a)
print('54 rational bandwidth balance checks and count variance passed')
