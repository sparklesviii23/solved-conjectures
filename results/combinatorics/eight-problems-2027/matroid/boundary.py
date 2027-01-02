from itertools import combinations
from collections import Counter
idx=list(range(1,8))
def add(*a):
 d=Counter()
 for c in a:d.update(c)
 return d
def mul(x,y):
 d=Counter()
 for a,u in x.items():
  for b,v in y.items():d[tuple(sorted(a+b))]+=u*v
 return d
def scale(k,x):return Counter({a:k*u for a,u in x.items()})
def prod(x,y,z):return mul(mul(x,y),z)
def dot(a,b):return (a&b).bit_count()%2
def var(i):return Counter({(i,):1})
p={i:var(7+i) for i in idx}
w=var(15)
a={i:add(var(i),w,*(p[j] for j in idx if not dot(i,j))) for i in idx}
out={h:add(*(a[i] for i in idx if dot(i,h))) for h in idx}
two={h:add(mul(p[h],p[h]),mul(w,w)) for h in idx}
b={h:add(two[h],*(mul(a[i],a[j]) for i,j in combinations(idx,2) if not dot(i,h) and not dot(j,h))) for h in idx}
I=out[4];P=add(*(b[h] for h in idx if dot(h,1)));Q=add(*(b[h] for h in idx if dot(h,2)))
S=add(*(prod(a[i],a[j],a[k]) for i,j,k in combinations(idx,3) if i^j^k),*(mul(two[h],out[h]) for h in idx),scale(8,prod(w,w,w)))
R=add(scale(8,mul(P,Q)),scale(-7,mul(I,S)))
from fractions import Fraction
from pathlib import Path
import json

if not __debug__:
    raise RuntimeError('Assertions required')
cert=json.loads(Path(__file__).with_name("boundary.json").read_text())
for num,den,d,terms in cert:
    assert num>0 and den>0
    for x,s in terms:
        for y,t in terms:
            R[tuple(sorted(d+x+y))]-=Fraction(num*s*t,den)
assert min(R.values())>=0
print(len(cert),"squares,",len(+R),"positive remainder coefficients")
for d in range(4):
    z=Fraction(1,2**(d+1)-1)
    f=2*(d+1)*(2+z)/(d+2)
    g=f*4*(d+1)*(4+3*z)/(d+3)
    assert 3<=f<=4 and g-28*(f-2)<=8*(f-3)**2
print("Small block dimensions passed")
