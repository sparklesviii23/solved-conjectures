from fractions import Fraction as F

V=F('0.79313')
alpha=(1-V)/3
def gamma(W):
    return (W-V)/(3*W)
def spread(p):
    return 4*p/(1+p)**2
assert (3+6*V)*(6*V-3)**2>24
r=F('.386861')
s=F('.401')
assert 0<r<s<2*r<1
g4=gamma(F('.83'))
assert (r/(2-r))**2<spread(g4)
D=(s*s/100+F(16,5)*r*(s-r))/(2-s/10)**2
P=F('.001247')
M=F('.000118')
assert D<spread(P)
C=F('1.01085')
assert (1+P)/(1-s/20)<C*C and (C-1)**2<M<P<alpha
k=(alpha-P)/(2*V)
bound=P-(P-M)*k
g5=gamma(F('.796'))
assert 0<k<1 and bound<g5
for name,x in [('squared spread cap',D),('minimum price fraction',k),('loss cap',bound),('required loss',g5),('strict gap',g5-bound)]:
    print(name,x,float(x))
