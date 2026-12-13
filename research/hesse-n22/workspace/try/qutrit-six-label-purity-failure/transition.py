"""Rational isolation of the contact threshold of two circular triples."""
from math import isqrt
from fractions import Fraction as Q
assert __debug__
P=10**65
def rt(x):
    assert x>0
    y=isqrt(x.numerator*P*P//x.denominator)
    assert y*y*x.denominator<=P*P*x.numerator<(y+1)**2*x.denominator
    return Q(y,P),Q(y+1,P)
S,T=rt(Q(3))
def eval_t(v,t):
    # F = a(b+2d)+sqrt(3)d, F_t = -(b+2d)/a + a/(2b) + (2a+sqrt(3))/(2d).
    a,A=rt(1-v-2*t);b,B=rt(t);d,D=rt(v+t)
    L=a*(b+2*d)+S*d;U=A*(B+2*D)+T*D
    dl=-(B+2*D)/a+a/(2*B)+(2*a+S)/(2*D)
    du=-(b+2*d)/A+A/(2*b)+(2*A+T)/(2*d)
    return L,U,dl,du
def f(v):
    x=Q(0);y=(1-v)/2
    for _ in range(118):
        t=(x+y)/2
        l,u,dl,du=eval_t(v,t)
        if dl>0:x=t
        elif du<0:y=t
        else:break
    # Global tangent bound on an interval of length below one.
    a,b=l,u+max(abs(dl),abs(du))
    assert 0<b-a<Q(1,10**29)
    return a,b
def sign(v,r2):
    l,u=f(v)
    if v*v<r2*l*l:return -1
    assert v*v>r2*u*u
    return 1
def bracket(name,x,y,test,N=16):
    assert test(x)<0<test(y)
    for _ in range(105 if N>20 else 66):
        t=(x+y)/2
        if test(t)<0:x=t
        else:y=t
    D=10**N
    p=x*D//1;q=-(-y*D//1)
    assert q==p+1 and test(Q(p,D))<0<test(Q(q,D))
    print(name,p,q,"denominator",D)
    return Q(p,D),Q(q,D)
def r2(x):return x*(1-x)/(1+x)**2
def constants():
    # Bound the envelope on [.78,.84] and its supporting slope.
    a,A=rt(Q(22,100));d,D=rt(Q(78,100))
    assert d*(2*a+S)>3*Q(78,100)
    assert -d/A+(2*A+T)/(2*d)<-Q(1,3)
    a,A=rt(Q(16,100));d,D=rt(Q(84,100))
    assert -2*d/A+(2*A+T)/(2*d)<-3
    assert D*(2*A+T)+Q(16,1200)<Q(234,100)
    assert Q(234,100)**2<8*Q(84,100)**2
    assert d*(2*a+S)>Q(231,100)
    _,r=rt(Q(5))
    assert max(r/2+2/S,r/4+T)<Q(231,100)
    assert 1/(Q(6,5)+Q(2,15))<Q(78,100)
    assert 1/(Q(3,2)+r)>Q(22,100)
    print("envelope and price bounds PASS")
def main():
    constants()
    for x in (Q(1,5),Q(1,3),Q(1,2)):
        bracket("contact "+str(x),Q(78,100),Q(84,100),lambda v:sign(v,r2(x)))
    def poly(z):
        u=3+6*z
        return u*(u-6)**2-24
    l,u=bracket("Hesse",Q(79,100),Q(80,100),poly,26)
    L=f(u)[0];U=f(l)[1]
    def critical(x):
        if r2(x)*U*U<l*l:return -1
        assert r2(x)*L*L>u*u
        return 1
    bracket("lower x",Q(1,5),Q(1,3),critical,15)
    bracket("upper x",Q(1,3),Q(1,2),lambda x:-critical(x),15)
    print("PASS")
if __name__=="__main__":main()
