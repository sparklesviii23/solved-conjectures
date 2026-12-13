from fractions import Fraction as F
def q(x):return F(str(x))
# caps on scalar and angular terms
assert 2*q('.023')/9 < q('.0715')**2
assert 2*q('.18')/9 == q('.04')
assert (2*q('.018')/3)**2/2 <= q('.0085')**2
assert q('.0085')**2/(4*q('.081')) < q('.000224')
assert q('.081')*q('.075')+q('.000224')/q('.075')<q('.01')
assert q('.000224')/q('.075')<q('.003')
assert q('.409')**2>F(1,6)
assert q('.081')*q('.409')+q('.000224')/q('.409')<q('.034')
assert 3*(q('.0715')/2+q('.04')/(2*q('.0715'))+q('.034')/2)<1
assert 3*(q('.0715')+q('.01'))<F(1,4)
# lower bound 15t^4 by its tangent at 1/8
t=F(1,8)
a=3*q('.0715')*F(9,4)
b=60*t**3-3*q('.081')
c=F(1,4)-45*t**4-3*(q('.0715')+q('.003'))
assert a>0 and 4*a*c>b*b
print('PASS rational bounds, quadratic discriminant',b*b-4*a*c)
