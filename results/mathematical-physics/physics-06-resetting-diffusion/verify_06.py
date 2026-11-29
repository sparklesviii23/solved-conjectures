from math import exp, expm1, log, sqrt
from itertools import product
L,x=1.0,0.4
def f(s,y,mu,D,r,b):
    k=sqrt((s+r)/D+mu**2/(4*D**2))
    def j(z,b):
        d=abs(z-b)
        return exp((2*b-1)*mu*d/(2*D)-k*d)*expm1(-2*k*(L-d))/expm1(-2*k*L)
    R=r/(s+r)
    Ax=1-j(x,0)-j(x,1); Ay=1-j(y,0)-j(y,1)
    return j(x,b)+R*Ax*j(y,b)/(1-R*Ay)
n=0
for y,mu,D,r,b in product((0.2,0.4,0.7),(-1.3,0,1.1),(0.7,1.5),(0.5,2),(0,1)):
    s=10**6; d=min(abs(x-b),abs(y-b)); a=d/sqrt(D)
    obs=f(s,y,mu,D,r,b); g=exp(log(obs)+a*sqrt(s))
    C=exp((2*b-1)*mu*d/(2*D))
    if abs(x-b)<=abs(y-b):
        B=d*(r+mu**2/(4*D))/(2*sqrt(D))
        assert abs(sqrt(s)*(1-g/C)-B)<0.005
    else:
        assert abs(s*g/(r*C)-1)<0.005
    n+=1
print(f"{n} numerical asymptotic diagnostics passed across reset sides, equal reset position, drift, diffusion, and rates.")
