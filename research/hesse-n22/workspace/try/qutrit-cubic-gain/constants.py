"""Rational endpoint and one-variable Bernstein checks, no floating point."""
from fractions import Fraction as F
from math import isqrt,comb
if not __debug__: raise RuntimeError("Assertions required")
def root(x,upper=True):
    assert isinstance(x,F) and x>=0
    M=10**30
    v=isqrt((x*M*M).numerator//(x*M*M).denominator)
    assert F(v,M)**2<=x<F(v+1,M)**2
    return F(v+int(upper),M)
def cube(b,n,u,k):
    # smallest centered third moment of a positive spectrum
    c=b*b/n+u
    assert (k-1)*c<=b*b<=k*c
    d=c-b*b/k
    return (b**3/k**2+3*b*d/k-(k-2)*root(d**3/(k*(k-1)))
            -b**3/n**2-3*b*u/n)
Q=F('1.3239')
B=F(2,3)
z=F('.042933')
assert F(9,4)-9*root(F(3,10)*F(1,30))>Q
for x in [F(1,30),z]:
    cm=cube(F(1),6,x,5)
    assert cm<0
    val=F(9,4)+9*((3-root(F(5),False))/4*cm/x-root(x/6))
    assert val>Q
    print("weighted endpoint",x,">",int(val*10**6),"/ 1000000")
for x,k in [(z,5),(F(1,18),5),(F(1,18),4),(Q/F('22.5'),4)]:
    val=F(9,4)+9*(cube(F(1),6,x,5)+cube(B,8,x,k))/x
    assert val>Q
    print("spectral endpoint",x,k,">",int(val*10**6),"/ 1000000")
# coefficient of nu, with 9/2 factored out
def slack(x,q):
    u=1-F('4.5')*x+2*q/15
    return F('.78985')*q+F('4.5')*F('.17364')-F('.18')*u
def margin(x,q):
    return slack(x,q)+F('1.175')*x*(q+F('.675'))**2-F('4.28')*(F('.375')+q*x)
assert F('.78985')-F('.18')*2/15-F('4.28')/6>0
assert margin(F(0),Q)>0 and margin(Q/F('22.5'),Q)>0
# convex cubic on the right, with positive coefficients from the join
def at(q): return margin(q/F('22.5'),q)
c1=F('.78985')-F('.024')+(F('.81')+F('1.175')*(Q+F('.675'))*(3*Q+F('.675'))-2*F('4.28')*Q)/F('22.5')
c2=(F('1.175')*(3*Q+F('1.35'))-F('4.28'))/F('22.5')
c3=F('1.175')/F('22.5')
assert min(c1,c2,c3)>0
for h in range(4): assert at(Q+h)==at(Q)+h*c1+h**2*c2+h**3*c3
print("gain > 4.28, join margin",at(Q))
assert F('.0085')**2<5*F('.081')*F('.00018')
def d(t): return F('.081')*t+F('.00018')/t
assert d(F('.075'))<=F('.0085')
def intercept(x,h,q):
    u=1-F('4.5')*x+2*q/15
    k=F(2,9)*(F('.0195')*(1-F('4.5')*x)+F('.0025')*u)
    return F(2,9)*slack(x,q)-F('4.5')*(h/4+k/h)
def check(p,l,r):
    n=len(p)-1
    v=[sum(p[j]*comb(j,i)*l**(j-i)*(r-l)**i for j in range(i,n+1)) for i in range(n+1)]
    b=[sum(v[j]*F(comb(i,j),comb(n,j)) for j in range(i+1)) for i in range(n+1)]
    if min(b)>0:return 1
    assert r-l>F(1,100000)
    return check(p,l,(l+r)/2)+check(p,(l+r)/2,r)
for l,r,h in [('.075','.225','.13'),('.225','.28','.137'),('.28','.35','.147'),('.35','.41','.16')]:
    l,r,h=map(F,(l,r,h))
    f=intercept(F(0),h,Q)
    g=intercept(F(1),h,Q)-f
    assert intercept(F(0),h,Q+1)>f and g>0
    if l==F('.075'):
        assert f>F('4.5')*F('.0085')
    assert l*l*F('.081')>F('.00018')
    assert 1>F('4.5')*(h*F('.4')+F('.02')/h+F('.8')*max(F('.0085'),d(r)))
    p=[-F('4.5')*F('.00018'),f,-F('4.5')*F('.081'),g]
    print("AM-GM",l,r,h,"positive boxes",check(p,l,r))
assert F('.41')**2>F(1,6)
print("PASS")
