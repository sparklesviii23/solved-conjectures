"""Polynomial reductions for the two symmetric slice boundaries."""
from fractions import Fraction as F
def check(full_constant=9,anchor_constant=3):
    # Evaluate quadratic polynomials on a quadratic root via the relation
    # t^2 = linear*t + constant. Coefficients in increasing order.
    def product(a,b,L,C):
        return (a[0]*b[0]+C*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+L*a[1]*b[1])
    # t=sqrt(1+2x); t^2+t-3=0, 1.30<t<1.31
    L,C=-1,anchor_constant
    x=(F(C-1,2),F(L,2));xx=product(x,x,L,C)
    r=product((2*x[0]-1,2*x[1]),(0,1),L,C)
    assert (1-x[0]+2*xx[0]+r[0],-x[1]+2*xx[1]+r[1])==(F(1,2),0)
    assert F(130,100)**2+F(130,100)-3<0<F(131,100)**2+F(131,100)-3
    # 121p^2-94p+9=0 implies (11p-5)^2=16(1-p).
    L,C=F(94,121),F(-full_constant,121)
    assert product((-5,11),(-5,11),L,C)==(16,-16)
    f=lambda p:121*p*p-94*p+9
    assert f(F(66,100))<0<f(F(67,100))
    # Full polar determinant cutoff. Writing s=sqrt(12),
    # K=(s+1)^2/(s-1)^2 gives 4K/(1+K)^2=121/169.
    L,C=F(38,529),F(167,529)
    assert product((-5,23),(-5,23),L,C)==(192,-192)
    f=lambda x:529*x*x-38*x-167
    assert f(F(59,100))<0<f(F(60,100))
    assert F(4,5)**2*(3-2*F(4,5))>=F(7,8)
    assert F((12-1)**2,(12+1)**2)==F(121,169)
if __name__=='__main__':
    import sys
    check()
    if '--mutations' in sys.argv:
        for a,b in [(10,3),(9,4)]:
            try:check(a,b)
            except AssertionError:print('rejected symmetric threshold mutation')
            else:raise ValueError('mutation accepted')
    print('exact: symmetric slice roots and full polar determinant reduction')
