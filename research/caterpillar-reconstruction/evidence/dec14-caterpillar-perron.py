"""Exact arithmetic checks for dec14-caterpillar-perron.md (not a finite proof)."""
from fractions import Fraction as Q
from math import comb
from itertools import product

class Field:
    """Q[alpha], alpha^2=5/4."""
    def __init__(self,a,b=0):
        if isinstance(a,Field): self.c=a.c
        else: self.c=Q(a),Q(b)
    def __add__(self,y):
        a,b=self.c; c,d=Field(y).c
        return Field(a+c,b+d)
    __radd__=__add__
    def __neg__(self):
        a,b=self.c;return Field(-a,-b)
    def __sub__(self,y): return self+-Field(y)
    def __rsub__(self,y): return y+-self
    def __mul__(self,y):
        a,b=self.c;c,d=Field(y).c
        return Field(a*c+Q(5,4)*b*d,b*c+a*d)
    __rmul__=__mul__
    def __truediv__(self,y):
        a,b=Field(y).c
        return self*Field(a,-b)*(1/(a*a-Q(5,4)*b*b))
    def __rtruediv__(self,y):return Field(y)/self
    def __eq__(self,y):return self.c==Field(y).c
    def mod(self):
        return tuple(x.numerator*pow(x.denominator,-1,3)%3 for x in self.c)

a=Field(0,1)
g=[Q(i)-Q(3,2) for i in range(4)]
r=[1/(v-a) for v in g]
assert sum(r)==0 and sum(x*x for x in r)==10
pi=[x*x/10 for x in r]
assert [x.mod() for x in pi]==[(2,0),(0,2),(0,1),(2,0)]
assert sum(p*z for p,z in zip(pi,g))==a
# Solve next coefficient of lambda by sum x_i r_i=1.
c=(sum(v*x-x*x*v*v/2 for v,x in zip(g,r))-1)/10
s=[v*x-x*x*(v*v/2+c) for v,x in zip(g,r)]
assert sum(s)==1
def endpoint(e):
    return (sum(y-e*x*v/3 for v,x,y in zip(g,r,s)),
            sum(-e*y*v/3+x*(e*(5-v*v)/6+comb(e,2)*v*v/9)
                  for v,x,y in zip(g,r,s)))
ends={}
for i in range(1,201):
    x,y=endpoint(i)
    assert x==1-Q(4*i,3) and y==a*Q(i*(2*i-5),9)
    ends[i]=(x,y)
for u,v in product(ends,repeat=2):
    x,y=ends[u]; z,w=ends[v]
    T=u+v; J=(4*u-3)*(4*v-3)
    assert 9*x*z==J and (y/x+w/z)/a+Q(T,3)==Q(T,6)+Q(7,12)+Q(7*(4*T-6),8*J)
k={}
mom=[sum(p*i**m for i,p in enumerate(pi)) for m in range(129)]
for m in range(1,129):
    k[m]=mom[m]-sum(comb(m-1,i-1)*k[i]*mom[m-i] for i in range(1,m))
    assert k[m].mod()==((0,1) if m==1 else (0,2) if m%2 else (1,0))
for P in range(2,100):
    assert 2**(400*P-54*P-16)>48**(48*P+12)
print(len(ends),len(ends)**2,len(k),98)
