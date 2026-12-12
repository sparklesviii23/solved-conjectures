"""Rational checks for moment estimates, Hesse rounding and reconstruction."""
from fractions import Fraction as Q
if not __debug__:raise ValueError('Run without -O')
def bounds(h=Q(1,5000000),eta=Q(6,1000)):
    # All constants multiplying h are upper bounds.
    f=Q('9.001');g=Q('9.01');q=Q('6.4')
    assert 1-12*h>0 and 9/(1-12*h)<f
    assert f*f<2*q*q
    assert (Q('.49999'))**2<Q('.25')-q*h
    assert f/Q('.99999')<g
    row=Q('12.75')
    assert 2*g*g<row*row
    s=Q('10.4');d=Q('11.65')
    assert 144*(Q('.75')+f*h)<s*s
    assert s*s/2+f*f<d*d
    assert 2*row*(3+row*h)+4*s<119
    assert 12<Q('3.4642')**2
    assert 2*2*row*(Q('3.4642')+2*row*h)+16*d<365
    assert 15<Q('3.874')**2
    assert row*h<Q('.001')
    assert 2*row*Q('3.874')+(Q('3.4642')+2*row*h)*Q('4.001')*row+16*d<465
    assert 6*465==2790 and 3*119==357 and 2*119==238 and 4*119+2*365==1206
    # The smallest eigenvalue of the ideal four-column Gram matrix
    # lies between -g*h and g*h. The other three have product at most
    # |e_3| plus g*h times the absolute sum of three pairwise products.
    assert 8*g*(2+3*Q('2.5')**2*g*h)<145
    print('moment, phase and determinant estimates PASS')
    # Near Hesse. q0 bounds -a for a=1-2 Re(z).
    E=238*h;V=1206*h;q0=2*eta
    M=(9-V+q0*(3-E))/(3+E+7*q0)
    assert M>Q('2.8')
    y=3-M
    b=5*q0+E
    assert y>0 and 6-2*y-2*b>0
    for _ in range(2):y=(V+b*b+5*q0*q0)/(6-2*y-2*b)
    assert y<Q('.0008') and y+b<Q('.061')
    assert Q('.34')*4*(1-(Q('.5')+eta)**2)>1
    col=Q('.025');gam=Q('.071')
    assert y+Q('.34')*(6*y+V)<4*(col-q*h)**2
    assert 8*col*col<gam*gam
    assert (3+2*s*h+gam)*gam+(3+s*h)*s*h<Q(1,4)
    err=s*h/3+gam*gam/(3*(3-s*h))
    assert 1-err>Q('.99')**2
    assert (Q(7,400)-err/Q('1.99'))**2>col**2/3 and Q(7,400)>err/Q('1.99')
    print('Hesse lattice and column alignment PASS')
    # Far reconstruction. The minimum ideal triple eigenvalue is above .232.
    t=Q('.232')
    assert t*(Q('1.5')-t)**2<Q(3,8) and t<Q('.5')
    assert t-g*h>Q('.48')**2 and g/Q('.96')<10
    assert Q('2.999')**2<9-Q('.001')
    assert Q(1,2)/(3+Q('2.999'))<Q('.61')**2*Q('.48')**2
    assert (10+q)/Q('.48')<60
    assert 2*Q(7,400)<Q('.86') and Q('.86')**2<1-Q(1,4)-q*h
    print('phased reference and column alignment PASS')
if __name__=='__main__':bounds()
