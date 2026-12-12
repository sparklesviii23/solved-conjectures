"""Filter, variance and pair comparisons for a strict six-contact separator."""
from fractions import Fraction as Q
from math import isqrt
assert __debug__
V=Q('.79313');W=Q('.796')
R=3/(1-V)-2
gamma=(W-V)/(3*W)
def lower(x):
    return Q(isqrt(x.numerator*10**38//x.denominator),10**19)
def bounds(t):
    x=1-t
    c=lower(x)
    return gamma*x*(1+c)**2/t**2,gamma*x*(1+c+Q(1,10**19))**2/t**2
def margin(a,b):
    kmin=bounds(b)[0]
    kmax=bounds(a)[1]
    zmin=(1-b*kmax/(1-b))/2
    zmax=(1-a*kmin/(1-a))/2
    mmax=(1-a)/(3-a)
    assert 0<zmin<=zmax and zmin>mmax
    return kmin+(zmin-mmax)**2*4*R/(R+1)**2-zmax**2
parts=[Q(i,100000) for i in range(12950,13175)]
gap=min(margin(a,b) for a,b in zip(parts,parts[1:]))
assert gap>Q(1,50000)
print('PASS',len(parts)-1,'intervals through',parts[-1],'slack > 1/50000')
r=Q('.3868')
pair=r+gamma/2*(r+(3-r)/R)
assert r+parts[-1]>Q('.38715') and pair>Q('.38715')
print('PASS sum of each pair exceeds 0.38715')
alpha=(1-V)/3
assert alpha<=Q(2,11) and R>1
print('PASS triple overlap lower bound',4*alpha*(1-alpha))
