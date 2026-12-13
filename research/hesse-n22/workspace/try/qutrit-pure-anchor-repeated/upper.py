from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from nets import *
from math import isqrt
u,t,p=map(F,('.715010523','.195421551','.476956666'))
w=4*u/3;x=w*w/(1+w*w)
a=p/2;s=(1-t)/2;b=s-a
g=(V+A)*t-A*s
d=g*(g+a-t)-a*t*x
r=(g+b)*d/(g-t*x)
c=F(isqrt(int(10**32*r))-1,10**16)
assert t>0 and s>0 and a>0 and b>0 and a*b>c*c
Y=values(u,16*c*c,t,p,F(0))
assert max(Y[1:])<0
z=Y[0]/(1+w*w)**5
print("c",c,"x",x)
print("lower and upper, units 1e-14",int(z*10**14),int(z*10**14)+1)
assert F('.00338972904')<z<F('.003389729051')
print("PASS")
