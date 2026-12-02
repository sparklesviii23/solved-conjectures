from fractions import Fraction as Q
from itertools import product
s0,s1=Q(1,2),Q(13,25)
u=lambda s:(s*s,(1-s)**2)
v0=(Q(1,20),Q(1,25));D=v0[0]-v0[1]
d=tuple(f*g for f,g in zip(v0,u(s0)))
a=tuple(f/g for f,g in zip(d,u(s1)))
G=(a[0]-a[1])/D;v1=tuple(x/G for x in a)
k=tuple((f/g)**2/G for f,g in zip(u(s0),u(s1)))
assert 0<G<1 and min(v1)>0 and k[0]>1
wplus=Q(1,25)
w0=((8*(v1[0]**2-v1[1]**2-v0[0]**2+v0[1]**2)+(k[1]-1)*wplus)/(k[0]-1),wplus)
w1=tuple(f*g for f,g in zip(k,w0))
def j(s,v,w,g):
 return [(Q(2),-4*g*a*b,g*a*a*c) for a,b,c in zip(u(s),v,w)]
assert j(s0,v0,w0,1)==j(s1,v1,w1,G)
def K(v,w):
 mu=tuple(Q(3,4)*(f-4*b*b) for f,b in zip(w,v))
 assert all(b*b<c<b for b,c in zip(v,mu))
 return tuple(c-3*b*b for b,c in zip(v,mu))
k0,k1=K(v0,w0),K(v1,w1)
assert v0[0]-v0[1]==v1[0]-v1[1]==D
assert k0[0]-k0[1]==k1[0]-k1[1]
assert tuple(x+v1[0] for x in v0)==tuple(x+v0[0] for x in v1)
assert tuple(x+k1[0] for x in k0)==tuple(x+k0[0] for x in k1)
for x,y in product((-1,0,1), repeat=2):
 T=[i for i in (1,1,x,y,-1,-1) if i]
 assert sum(a!=b for a,b in zip(T,T[1:]))<=3
print("Exact two-world smooth moment certificate and nine sign-pattern checks passed")
