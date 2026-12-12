"""Conservative rational comparisons for the polar stability theorem."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
r=F(1,10000)
eps=r*r
lo=F(31,4);hi=F(194,25)
b=lambda s:s*(s-6)/4
assert lo*(lo-6)**2<24<hi*(hi-6)**2
assert b(lo)>3 and b(hi)<F('3.42')
assert F(10,9)*b(hi)-F(1,3)+F(25,18)*eps<4
p=F(1,9)-4*r/3;q=F(1,9)+4*r/3
assert p>F('.11') and q<F('.112') and 1/(3*p)<F('3.01')
assert 4/(4*lo*6*p**3)<25
assert F(5,2)*(2*b(hi)+F(5,2)*eps)/(4*lo)+F(3,8)/lo<1
assert (b(hi+eps)+30*r)/(2*lo)<F('.23')
assert eps+30*r*F('.23')<F('.0007')
assert 25/(F('.3743')-F('.18'))<130 and 25/F('.18')<140
assert F('.3743')-140*eps>F('.374')
assert 5*q*F('.376')+7*q*130*eps<F('.749')/3
assert 7*p*F('.374')>F('.751')/3
print('moment gap, weights, determinant bands and pair counts verified')
assert F('.248')**2<4*F('.249')**3 and 4*F('.251')**3<F('.252')**2
assert F('1.23')/F('.248')<5
assert F('.13')/(F('.248')*2*F('.249'))<3
assert 141/F('.248')<600 and 5*30*r+600*eps<F('.016')
assert 1/(1-F('.52')**2)<F('1.25')**2
assert F('1.25')*5<7 and F('1.25')*600<800
assert (130*eps+F('.753')-1)/F('.252')<-F('.979')
assert 2*(1-F('.979'))<F('.21')**2
assert F('.21')+3*(7*30*r+800*eps)<1
assert 33**2>1050 and 10**2>84
assert F('32.5')**2>1050 and 7*F('32.5')+800*r*10<230
assert F(2,3)*F(5,2)*230**2<300**2
assert F('.49')**2<F('.249') and 10/F('.99')<11
assert (11+150)*r<F('.017')
print('phase, averaging and rounding estimates verified')
assert 12*r*F('3.01')**2+(2*F('3.01')+F('.017')+3)*F('.017')<F(1,4)
assert 1/(3*q)>2
assert (F(1,2)+F(1,3))*F('.017')**2<F(1,50)**2
assert 1+F(8,10**9)<1/(1-eps/(9-lo))
print('lattice, unitary alignment and cost ratio verified')
print('PASS')
