from fractions import Fraction as F
a,b,s,delta = F(1,4), F(3,4), F(5), F(1)
ell = b-a
u = lambda z: 1+z+z*z
ant = lambda z: z+z*z/2+z**3/3
mu = (ant(b)-ant(a))/ell
M = s-mu
assert (mu,M*ell,(M-delta)*ell) == (F(85,48),F(155,96),F(107,96))
def ratio(x):
    avg = (ant(x+ell)-ant(x))/ell
    p,q = M+avg-u(x),M+avg-u(x+ell)
    return p*q/((p-delta)*(q-delta))
assert ratio(a)==F(59,27)
xs = [F(i,100) for i in range(51)]
assert all(ratio(x)<ratio(y) for x,y in zip(xs,xs[1:]))
c,d,h = F(1),F(3,5),F(1,10)
for off in (F(0),F(3,5),F(1),F(2)):
    p = lambda z,m: (m-c-off)*z - d*z*z/2
    assert all(p(z+h,s+d*h)-p(z,s) == p(h,s+d*h) for z in xs)
print("Exact rational examples and diagnostic monotonicity checks passed.")
