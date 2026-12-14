"""Exact scalar part, using the earlier correlation estimate."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__: raise RuntimeError("Enable assertions")
def root(x):
    return Q(isqrt(int(10**24*x)),10**12)
h=Q(1,2)
B=Q(345,1000)
def lower(l,r,u,v):
    if l>=B:
        d=h-r
        u=max(u,d*(1-2*B+3*B*d/2)/(1-B))
    if v<u:return 10
    D=r*(h-r)**2+l*u/2
    k=Q(27,2)-3*v/D
    if k<=0:return -10
    J=Q(7,4)+7*u/2-(1-6*u)/(8*k)
    old=J+Q(812,1000)*root(6*D*32/21)-Q(20094,10000)
    if old>0:return old
    low=Q(1,4)+u/2
    high=Q(1,4)+v/2
    Dmax=l*(h-l)**2+r*v/2
    m=1-4*high-4*Dmax+6*low**2-max(abs(6*D-2*high**2),abs(6*Dmax-2*low**2))**2/(6*(1-3*high)**2)
    lhs=1+Q(7315,1000)*(J-Q(174,100))
    if lhs<=0:return old
    rhs=3167-1920*(3*h+3*u)+5232*v-738*m
    return max(old,6*D*lhs-rhs/1000)
stack=[(Q(1,6),B,Q(0),Q(1,8)),(B,Q(44,100),Q(0),Q(1,8))]
count=0
worst=10
while stack:
    l,r,u,v=stack.pop()
    count+=1
    g=lower(l,r,u,v)
    if g>0:
        worst=min(worst,g)
        continue
    if count>100000 or max(r-l,v-u)<Q(1,10**7):raise ArithmeticError(tuple(float(x) for x in (l,r,u,v,g)))
    if r-l>v-u:
        a=(r+l)/2
        stack.extend([(l,a,u,v),(a,r,u,v)])
    else:
        a=(u+v)/2
        stack.extend([(l,r,u,a),(l,r,a,v)])
print("PASS scalar boxes",count,"minimum certified slack in 1e-10 units",int(worst*10**10))
