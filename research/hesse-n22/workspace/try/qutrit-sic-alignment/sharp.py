"""Rational Bernstein check for the noiseless, one-variable inequality."""
from fractions import Fraction as F
from math import comb
if not __debug__:raise ValueError('Run without -O')
class P(list):
    def __init__(self,a):
        super().__init__(map(F,a if isinstance(a,list) else [a]))
    def __add__(a,b):
        b=P(b)
        return P([
            (a[k] if k<len(a) else 0)+(b[k] if k<len(b) else 0)
            for k in range(max(len(a),len(b)))])
    __radd__=__add__
    def __neg__(a):return P([-t for t in a])
    def __sub__(a,b):return a+-b
    def __rsub__(a,b):return b+-a
    def __mul__(a,b):
        b=P(b)
        c=[F(0)]*(len(a)+len(b)-1)
        for i,v in enumerate(a):
            for j,w in enumerate(b):c[i+j]+=v*w
        return P(c)
    __rmul__=__mul__
    def __pow__(a,k):return P(1) if not k else a*a**(k-1)
def check(name,p,a,b,count):
    n=len(p)-1
    vals=[]
    for i in range(count):
        q=P([a+i*(b-a)/count,(b-a)/count])
        t=P(0)
        for v in reversed(p):t=t*q+v
        assert t[-1]==0
        vals.extend(sum(t[j]*F(comb(k,j),comb(n,j)) for j in range(k+1))
                    for k in range(n+1))
    print(name,len(vals),'minimum',min(vals))
    assert min(vals)>=0
x=P([0,1])
h=F(1,2);r=F(9,10)
A=5-4*x;D2=4*(1+x)**2*(1-x**2)
K=46*x-4*x**2-F(43,4)
H=5*x**2-h
J=K-8*(x-h)
check('decreasing',16*D2-A**4*H,h,r,4)
check('positive side',A**2*H+J,h,r,4)
check('endpoint',(A**2*H+J)**2-64*D2*H,h,r,4)
check('global minimum',A**2*J-16*D2,r,F(1),4)
print('PASS')
