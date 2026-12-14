import sympy as s
q=s.symbols('q')
B=[sum(q**j for j in range(4) if i!=j) for i in range(4)]
def P(f):return s.Poly(f,q,modulus=3)
p=P(q*q-q-1); Q=P(q)
def deriv(f):
 h=P(0)
 for i in range(4):
  t=Q**(3-i)
  for k in range(4):
   if i!=k:t*=P(B[k])**f
  h+=t
 def dlog(z):
  return z.diff(),z
 def sub(a,b):
  x,y=a;r,t=b
  return x*t-y*r,y*t
 f0=sub(dlog(h),dlog(Q**3*(P(B[1])*P(B[2])*P(B[3]))**f))
 fa=sub(dlog(h),dlog(Q**2*(P(B[0])*P(B[2])*P(B[3]))**f))
 def res(pair,Pm):
  a,b=pair;g=s.gcd(a,b);a,b=a.exquo(g),b.exquo(g)
  assert b.rem(Pm).is_zero==False
  return a.rem(Pm)*s.invert(b,Pm)%Pm
 r=res((f0[0]*Q,f0[1]),Q**(K-3)); r2=res(fa,p**(K-1))
 return [int(r.nth(i))%3 for i in range(K-3)]+[int(r2.nth(i))%3 for i in range(2*K-2)]
for K in [6]:
 M=s.Matrix([deriv(f) for f in range(K)])
 from sympy.polys.matrices import DomainMatrix
 A=DomainMatrix.from_Matrix(M).convert_to(s.GF(3))
 assert A.rank()==6
 print("initial rank", A.rank(), "rows",M[:,[0,1,2,4,5,7]])
def Lj(j):
 return sum(q**(1-c)*B[c]**(-j) for c in (0,2,3))
def reduced(f):
 a,b=s.together(f).as_numer_denom()
 return (P(a)*s.invert(P(b),p)).rem(p).as_expr()
# At alpha, derivative of L_j-B1*L_{j+1} depends only on j mod 24.
for j in range(3,27,3):
 # B powers can be evaluated at alpha; derivative of B^{-j} vanishes.
 a=sum((1-c)*q**(-c)*B[c]**(-(j%8)) for c in (0,2,3))-s.diff(B[1],q)*Lj((j+1)%8)
 out=reduced(a)
 print("j",j,"mod24:",out)
 assert (out==0)==(j==3)
d2=reduced(s.diff(Lj(3)-B[1]*Lj(4),q,2))
print("exceptional second derivative:",d2)
assert d2!=0
