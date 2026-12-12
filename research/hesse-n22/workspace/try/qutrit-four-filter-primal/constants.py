"""Exact endpoint and loss checks for the four-label reduction."""
from fractions import Fraction as Q
if not __debug__:raise RuntimeError('Assertions required')
W=Q(163,200)
alpha=Q(37,600)
m=Q(363,1000)
assert 1-3*alpha==W
assert (1-alpha)**2*(1+m)**2<4*m*(1+alpha)**2
a,b=Q('0.60249'),Q('0.52345')
assert a*a<m and b*b<1-2*m
assert (4-m+2*a+2*b)*alpha>m
print("rank-one deletion thresholds pass",m,alpha)
def extension(W,V,M):
    # Condition number squared <= M. Check ((sqrt(M)-1)/(sqrt(M)+1))^2 <= (W-V)/(3W).
    c=(W-V)/(3*W)
    assert 0<c<1 and M>=1
    assert (1-c)**2*(M+1)**2 <= 4*M*(1+c)**2
    print("visibility",V,"max squared condition number",M)
for V,limit in [(Q(79313,100000),Q('.315')),(Q('.796'),Q('.297')),(Q('.794'),Q('.31'))]:
    extension(W,V,1/(1-limit))
print("PASS")
