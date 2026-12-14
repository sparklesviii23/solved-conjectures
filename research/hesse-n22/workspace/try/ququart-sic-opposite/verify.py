"""Exact scalar checks for four columns of a ququart SIC."""
from fractions import Fraction as Q
from math import comb
if not __debug__:raise ValueError("assertions required")
lo=Q(2211,10000);hi=Q(5075,10000);sz=Q(32,5)
assert (Q(2,5)-lo)**2>Q(4,125)
middle=sz-2*lo-11*hi
assert lo<middle<hi
gap=sz*Q(12,25)-2*lo**2-11*hi**2-middle**2
assert gap>0
print("PASS pair moment gap",gap)
v=Q(7832,10000)
T=4*(1+3*v);A=(T-4)/2
F=lambda r:(A*A+2*r-Q(24,5))**2/(4*T)-2*A*r-Q(36,25)-hi
assert (A*A+2-Q(24,5))/T-2*A<0
r0=Q(5518,10000)
assert r0*r0<hi*Q(3,5) and F(r0)<3*lo-Q(36,25)
print("PASS y cap",F(r0))
# For all roots r in [0,1] with r>=.30, verify the quartic inequality.
c=Q(32,1000);a=Q(22,100);margin=Q(27,10000)
G=lambda r:Q(2,5)-margin-r*r/hi-a*F(r)+c*F(r)**2
def bern(l,h):
    vals=[G(l+(h-l)*i/4) for i in range(5)]
    # Forward differences for equally spaced points. Convert falling factorials.
    p=[Q(0)]*5
    basis=[Q(1)]
    for j in range(5):
        for k,b in enumerate(basis):p[k]+=b*vals[0]
        vals=[x-y for x,y in zip(vals[1:],vals)]
        basis=[(4*x-j*y)/(j+1) for x,y in zip([0]+basis,basis+[0])]
    return [sum(p[k]*comb(i,k)/comb(4,k) for k in range(i+1)) for i in range(5)]
cut=Q(30,100)
assert F(cut)<3 and a-6*c>0
assert cut**2/hi+a*Q(3,10)<Q(2,5)-margin
m=min(min(bern(Q(j,100),Q(j+1,100))) for j in range(30,100))
assert m>0
print("PASS quartic Bernstein lower bound",m)
var=Q(6,25)**2/(4*Q(3,16))-Q(27,625)
assert var==Q(336,10000)
assert c*Q(3,5)*var<margin/4
print("PASS final contradiction gap",margin/4-c*Q(3,5)*var,"visibility",v)
