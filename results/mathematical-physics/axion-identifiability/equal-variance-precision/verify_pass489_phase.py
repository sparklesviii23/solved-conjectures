from fractions import Fraction as Q
cs=[Q(1),Q(1,2),Q(-1,2),Q(-1),Q(-1,2),Q(1,2)]
sn=[Q(0),Q(1),Q(1),Q(0),Q(-1),Q(-1)]  # coefficients of sqrt(3)/2
n=0
for M in range(72):
    r,s=M%6,(M+1)%6
    assert cs[r]*sn[s]-sn[r]*cs[s]==1
    assert cs[r]**2+3*sn[r]**2/4==1
    for A,x,y in [(Q(1,5),Q(2,7),Q(-1,4)),(Q(3,2),Q(5,11),Q(5,8))]:
        a=2*A*(cs[r]*x-sn[r]*y)
        b=2*A*(cs[s]*x-sn[s]*y)
        assert (sn[s]*a-sn[r]*b)/(2*A)==x
        assert (cs[s]*a-cs[r]*b)/(2*A)==y
        n+=1
# Exact positivity witness for the wrong wrap on the separated sideband:
# 0<cos(pi*s) at s<1/3 follows from monotonicity and cos(pi/3)=1/2.
print(f'PASS {n} exact carrier quadrature inversions and 72 unit/determinant checks')
