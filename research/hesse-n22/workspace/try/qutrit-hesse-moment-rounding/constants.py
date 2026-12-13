"""Exact rounding constants."""
from fractions import Fraction as F
def r(x):return F(str(x))
if not __debug__:raise RuntimeError('Assertions required')
t=r('.0015')
lo,hi=r('.109'),r('.114')
assert F(1,9)-4*t/3>lo and F(1,9)+4*t/3<hi
assert 2*lo**2*r('6.5')**2>1 and 6*lo**3*129>1
assert r('6.5')*t<r('.01') and 3*(r('6.5')*t)**2<r('.017')**2
assert 21*r('6.5')**2<r('29.8')**2
assert 129*t*t<r('.0004')
assert 129*t*t+r('.017')**2/20<r('.4')*r('.028')**2
assert 2*r('.017')+3*r('.002')/r('.74')<r('.21')**2
assert (2*r('.21'))**2<2*r('.74')
assert r('.235')**2<4*r('.24')**3<4*r('.26')**3<r('.266')**2
assert 1/r('.235')<r('4.26')
assert r('.142')<r('.48')
assert (1-r('.108')/r('.52'))/r('.235')<r('3.4')
assert (r('4.26')*r('.028')+r('3.4')*r('.017'))<r('.18')
assert r('.733')**2<1-r('.68')**2 and r('.866')**2<F(3,4)
assert 1+(r('1.18')/(r('.733')+r('.866')))**2<r('1.25')**2
assert 2*(1-r('.231')/r('.266'))<r('.52')**2
assert (r('.52')+3*r('1.25')*r('.18'))**2<3
assert r('4.26')**2/8<r('1.51')**2
assert r('1.25')**2*((r('4.26')**2*129/r('.4'))+(r('4.91')*r('29.8'))**2)<208**2
assert r('.489')**2<r('.24') and r('.51')**2>r('.26')
assert 2*(r('6.5')*t/r('.989'))**2+r('.255')*F(5,3)*(208*t)**2<r('.205')**2
# H'-G bound using row norms
assert 9*lo>r('.99')**2 and 9*hi<r('1.014')**2
assert F(1,3)/lo<r('1.75')**2
assert (1+r('1.014'))*r('1.75')*12*t/r('1.99')<r('.032')
e=r('.205')+r('.032')
assert (3*e+e**2)**2<F(12,16)
assert F(1,3)/hi>2
assert F(5,6)*r('.205')**2<F(1,25)
print('PASS moment cap',t*t,'RMS cap',t/3,'alignment squared upper',F(5,6)*r('.205')**2)
