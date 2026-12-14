"""Cube-root graph determinant jets in filled.md; only standard library."""

from fractions import Fraction as F
from itertools import permutations
from functools import reduce
from math import factorial
class K:
 def __init__(s,a,b=0): s.a,s.b=F(a),F(b)
 def __add__(s,x):
  if isinstance(x,K):return K(s.a+x.a,s.b+x.b)
  if isinstance(x,(int,F)):return K(s.a+x,s.b)
  return NotImplemented
 __radd__=__add__
 def __neg__(s):return K(-s.a,-s.b)
 def __sub__(s,x):return s+(-x)
 def __rsub__(s,x):return x+(-s)
 def __mul__(s,x):
  if isinstance(x,K):return K(s.a*x.a-s.b*x.b,s.a*x.b+s.b*x.a-s.b*x.b)
  if isinstance(x,(int,F)):return K(s.a*x,s.b*x)
  return NotImplemented
 __rmul__=__mul__
 def __truediv__(s,x):
  if isinstance(x,K):
   return s*K(x.a-x.b,-x.b)/(x.a*x.a-x.a*x.b+x.b*x.b)
  if isinstance(x,(int,F)):return K(s.a/x,s.b/x)
  return NotImplemented
 def __rtruediv__(s,x):return x*(K(1)/s)
 def __bool__(s):return bool(s.a or s.b)
 def __pow__(s,i):return reduce(lambda a,b:a*b,[s]*i,K(1)) if i>=0 else 1/(s**(-i))
 def __repr__(s):return f'{s.a}'if not s.b else f'{s.a}+({s.b})w'
o=K(0,1)
Dg=6
class R:
 def __init__(s,c):
  if isinstance(c,(int,F,K)):c=[c]
  s.p=tuple(K(x) if not isinstance(x,K) else x for x in c)[:Dg]
  while s.p and not s.p[-1]:s.p=s.p[:-1]
 def at(s,i):return s.p[i] if i<len(s.p)else K(0)
 def __add__(s,x):
  if not isinstance(x,R):x=R(x)
  return R([s.at(i)+x.at(i) for i in range(max(len(s.p),len(x.p)))])
 __radd__=__add__
 def __neg__(s):return R([-a for a in s.p])
 def __sub__(s,x):return s+(-x)
 def __rsub__(s,x):return x+(-s)
 def __mul__(s,x):
  if not isinstance(x,R):
   if isinstance(x,(int,F,K)):return R([u*x for u in s.p])
   return NotImplemented
  p=[K(0)]*min(Dg,max(0,len(s.p)+len(x.p)-1))
  for i,u in enumerate(s.p):
   if u:
    for j,v in enumerate(x.p[:Dg-i]):
     if v:p[i+j]+=u*v
  return R(p)
 __rmul__=__mul__
 def __truediv__(s,x):
  if not isinstance(x,R):return R([v/x for v in s.p])
  t=[]
  for i in range(Dg):
   t.append((s.at(i)-sum((x.at(i-j)*w for j,w in enumerate(t)),K(0)))/x.at(0))
  return R(t)
 def __rtruediv__(s,x):return R(x)/s
 def __pow__(s,i):
  r=R(1)
  if i<0:return 1/(s**(-i))
  while i:
   if i%2:r=r*s
   i//=2;s=s*s
  return r
 def __repr__(s):return str(s.p)
 def __bool__(s):return bool(s.p)
def psum(A,B):return [a+b for a,b in zip(A,B)]
def scale(A,z):return [a*z for a in A]
def mul(A,B,cp=None):
 x=[R(0)]*(len(A)+len(B)-1)
 for i,a in enumerate(A):
  if a:
   for j,b in enumerate(B):
    if b:x[i+j]+=a*b
 if cp is not None:
  while len(x)>=len(cp):
   z=x.pop()
   for j,u in enumerate(reversed(cp[:-1])):x[-1-j]-=z*u
 return x
def det(A):
 n=len(A)
 val=R(0)
 for p in permutations(range(n)):
  z=R(1)
  for i,j in enumerate(p):z*=A[i][j]
  val+=(-1)**sum(x>y for i,x in enumerate(p)for y in p[i+1:])*z
 return val
def mp(v):return reduce(lambda a,b:mul(a,b),v,[R(1)])
def setup(h=0):
 z=R([0,1]);q=o*R([reduce(lambda x,j:x*(F(1,3)-j),range(i),F(1))/factorial(i)for i in range(Dg)])
 X=[q**i for i in range(4)]
 B=[sum(X)-x for x in X]
 D=[x*b**h for x,b in zip(X,B)]
 L=[scale(mp([ [D[j],R(1)] for j in range(4)if j!=i]),D[i])for i in range(4)]
 C=mp([[d,R(1)]for d in D])
 for l in L:
  for i,y in enumerate(l):C[i]-=y
 return z,q,X,B,L,C
def check(h,F0,U,V,T,rfirst=(1,1)):
 z,q,X,B,L,C=F0
 D=[B[3]**U*q**U,B[3]**U];r=[rfirst[0]/B[1]**U,rfirst[1]/B[2]**U]
 E=psum(scale(L[0],D[0]),scale(L[3],D[1]))
 P=psum(L[1],scale(E,r[0]));Q=psum(L[2],scale(E,r[1]))
 Uv=psum(scale(L[0],V),L[3])
 return det([mul(P,P,C),mul(P,Q,C),mul(Q,Q,C),mul(Uv,psum(P,scale(Q,-T)),C)])


def poly(power):
 return R([reduce(lambda x,j:x*(power-j),range(i),F(1))/factorial(i)for i in range(Dg)])

def low():
 global Dg
 units=(K(1),K(-1),o,o**2,-o,-o**2)
 eta=1+2*o
 for h in (0,1):
  d=3+4*h
  Dg=d+2
  F0=setup(h);z=F0[0]
  for U in (1,2,3):
   x=[]
   for v,t in ((0,0),(1,0),(0,1),(1,1)):
    y=check(h,F0,U,R(v),R(t))
    assert not any(y.p[:d])
    x.append(y)
   a=x[0];b=x[1]-a;c=x[2]-a;e=x[3]-a-b-c
   def val(v,t):
    if not isinstance(v,R):v=R(v)
    if not isinstance(t,R):t=R(t)
    return a+b*v+c*t+e*v*t
   t0=K(1) if h else o if U==1 else -o
   # initial coefficient proportional to (v-1)(t-t0)
   assert e.at(d)
   for v in (0,1):
    for t in (0,1):assert not (val(v,t).at(d)-e.at(d)*(v-1)*(t-t0))
   if U>=3:
    ds=((1,F(1,3),F(1,2),0,None,F(2,3)),
        (None,0,F(-1,3),F(1,3),1,-1))[h]
    for t,m in zip(units,ds):
     r=val(1,t).at(d+1);s=val(1+z,t).at(d+1)-r
     if m is None:assert r and not s
     else: assert s and not (r+m*s)
   # t=t0. D=t'/t; R=(1+2w)(v+1)/(v-1)
   # for U=1,h=1 nearest residue already prevents t=1
   for v in (0,-1):
    r=val(v,t0).at(d+1);s=val(v,t0*(1+z)).at(d+1)-r
    R0=eta*(v+1)/(v-1)
    if h: m=-(1+3*R0)/6 if U==1 else -(1+R0)/3
    else:m=(1-3*R0)/6 if U==1 else (R0-(9 if U==2 else 1))/6
    assert s and not (r+s*m), (h,U,v,r,s,m)
 print("Leading jets verified")

def high():
 global Dg
 Dg=7;F0=setup(0);z,q,X,B,L,C=F0
 count=0
 for T in (-2,4,10,16):
  for f2 in (0,1):
   for zeta in (0,1):
    for d in (F(0),F(1),F(2),F(2*T+1,9)):
     a=check(0,F0,1,q*poly(d),q**(-1)*(B[2]/B[1])**T*(1+zeta*z**3), (1+f2*z**3/F(9)*o,1-f2*z**3/F(9)*o**2))
     assert not any(a.p[:5])
     assert not (a.at(5)-729*(2+o)*(d-F(2*T+1,9))), (T,d,a)
     if d==F(2*T+1,9):
      assert not (a.at(6)-81*o*(F(2*(T+2)**2,9)-3-27*zeta)), (T,d,a)
     count+=1
 print("Exceptional jets",count)

def small():
 from math import gcd
 for k in range(2,8):
  for s in (1,-1):
   a,b=s,1
   for j in range(k-2):
    a,b=a+3*b,3*b-3*a
    g=gcd(a,b);a//=g;b//=g
   assert a%3
   T=sum((-1)**(i-1) for i in range(2,k))+s*(-1)**(k-1)
   for e in (0,1):
    if (T+e)%3:continue
    H=-1-F(3*b,a)
    assert not(H.denominator==1 and abs(H)<=4*(k-1)+1 and not (H+e)%4), (k,s,a,b,H,T,e)
 print("Small psi alternatives verified")

if __name__=="__main__":small();low();high()
