from fractions import Fraction as F
from math import factorial
x = [F(i,6) for i in range(7)]
T=F(3)
w=[]
for i, a in enumerate(x):
    p=[F(1)]
    for j,b in enumerate(x):
        if i==j: continue
        r=[F(0)]*(len(p)+1)
        for k,c in enumerate(p):
            r[k]-=b*c/(a-b)
            r[k+1]+=c/(a-b)
        p=r
    w.append(sum(c*T**k/(k+1) for k,c in enumerate(p)))
for k in range(len(x)):
    assert sum(a**k*z for a,z in zip(x,w)) == T**k/(k+1)
assert sum(abs(z) for z in w)>500
assert 4*12**60*8<factorial(60)
print('seven exact moment identities; signed extrapolation amplifies errors')
