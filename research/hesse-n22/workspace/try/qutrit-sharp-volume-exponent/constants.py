"""Independent rational endpoint estimates. No trigonometry is evaluated."""
from fractions import Fraction as F
if not __debug__:raise RuntimeError('Assertions required')
def cubic(c):return 8*c**3-6*c-1
C=F(93969262078590838,10**17)
U=C+F(1,10**17)
assert cubic(C)<0<cubic(U) and F(93,100)<C<U<F(94,100)
a,A=(5-4*U)/18,(5-4*C)/18
b,B=F(1,9)-A,F(1,9)-a
p,P=a-F(8,9)*(1-C*C),A-F(8,9)*(1-U*U)
assert F(68957,10**6)<a<A<F(68958,10**6)
assert p<P<0<b<B<a<A
def logbound(x):
    # log(x) = 2 atanh((x-1)/(x+1)), x>1.
    z=(x-1)/(x+1)
    assert 0<z<=F(1,2)
    n=48
    lo=2*sum(z**(2*k+1)/(2*k+1) for k in range(n))
    return lo,lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))
def expbound(t,T):
    # Round argument outwards and bound the exponential tail by a geometric series.
    scale=10**22
    t=F((t*scale)//1,scale)
    T=F(-((-T*scale)//1),scale)
    assert 0<t<=T<3
    g=h=L=H=F(1)
    n=36
    for k in range(1,n+1):
        g*=t/k;h*=T/k
        L+=g;H+=h
    return L,H+h*T/(n+1)/(1-T/(n+2))
def powers(x,e):
    L,H=logbound(x)
    return expbound(e*L,e*H)
def endpoint(e):
    m,M=powers(F(3),e)
    n,N=powers(F(4,3),e)
    return 2*p/m+a*n-2*B,2*P/M+A*N-2*b
lo=F(1318447404698,10**12);hi=lo+F(1,10**12)
assert F(1318,1000)<lo<hi<F(1319,1000)
assert endpoint(lo)[1]<0<endpoint(hi)[0]
print("exponent between",lo,hi)
# The endpoint x=(1/3,1/3,4/3), and sigma=1.
E=F(3,2);m,M=powers(F(3),E);n,N=powers(F(4,3),E)
assert b*(2-2/m-N)>8*F(39,100000)
assert endpoint(E)[0]>8*F(39,100000)
delta=F(171,5000)
assert F(9,8)*endpoint(F(2))[0]>delta
print("conditional slack at power 3/2 exceeds 39/100000 times sigma off Hesse")
v=(1+4*C)/6;V=(1+4*U)/6
assert V+F(3,16)*endpoint(F(1))[1]<F(790183,10**6)
print("isotropic ceiling below 790183/1000000 at power 1, sigma=1")
mu=F(9,500);g=F(3,2000)
assert mu/36==g/3
assert 9*v-2*U-(1-C)>5
assert 5*(delta-mu-F(9,2)*g)>F(1,24)
assert F(8,3)*(1+U)<F(518,100)
assert F(8,3)*U*U-2<F(36,100) and 4*U*U-1<F(254,100)
assert F(254,100)*(F(518,100)+F(36,100))<8*(1+C)
print("primal gain",g,"times sigma with cyclic replacement",mu,"times sigma")
