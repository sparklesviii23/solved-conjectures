"""Exact rational endpoint check for the collision majorant in deficit.md."""
from fractions import Fraction as F
from math import comb, factorial
assert sum(F(1,k**3) for k in range(1,21))+F(1,800)<F('1.2025')
A,e,c=F('1.645'),F('2.718'),F('1.2825')
assert sum(F(1,factorial(k)) for k in range(7))>e
assert F('3.14159')**2/6>c*c and F('3.14160')**2/6<A

def values(j,s):
    def f(i):
        return A*F(i+1,2)**2*((i+1)/e)**(i-1)/s**(i+1)
    def S(i):
        return F('2.405')*F(i+3,3)**3*((i+3)/e)**i/s**(i+3)
    m,du=[1],[0]
    for a in range(j-2):
        m.append(sum(comb(a,i)*f(i+1)*m[a-i] for i in range(a+1)))
        du.append(sum(comb(a,i)*(f(i+2)*m[a-i]+f(i+1)*du[a-i]) for i in range(a+1)))
    v=sum(comb(j-2,i)*S(i)*m[j-2-i] for i in range(j-1))
    w=sum(comb(j-2,i)*(S(i+1)*m[j-2-i]+S(i)*du[j-2-i]) for i in range(j-1))
    return v,w

def test(j,r):
    n=r*r
    _,w=values(j,c/r-F('4.6')/n)
    v,_=values(j,c/(2*r))
    B=F(comb(j,2),n**j)
    main=B*F('1.01')*w/r
    tail=B*31*v*n**3/e**int(c*r/4)
    assert main+tail<j-1
    print(f'j={j:2d} n>={n:6d} bound/(j-1) < {(int((main+tail)*100000/(j-1))+1)/100000:.5f}')

for j in range(2,16):
    test(j,160 if j<=8 else 640)
