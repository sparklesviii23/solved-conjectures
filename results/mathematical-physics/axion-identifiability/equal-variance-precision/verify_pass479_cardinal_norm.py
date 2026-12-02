from fractions import Fraction as F
def T(j,x):
 a,b=1,x
 for _ in range(j): a,b=b,2*x*b-a
 return a
for nodes in ([F(1),F(0),F(-1)],[F(1),F(1,2),F(-1,2),F(-1)]):
 m=len(nodes)-1; w=[F(1,2)]+[F(1)]*(m-1)+[F(1,2)]
 h=[F(m)]+[F(m,2)]*(m-1)+[F(m)]
 for j in range(m+1):
  for k in range(m+1):
   assert sum(p*T(j,x)*T(k,x) for p,x in zip(w,nodes))==(h[j] if j==k else 0)
 for y in [F(i,50) for i in range(-50,51)]:
  L=[p*sum(T(j,x)*T(j,y)/h[j] for j in range(m+1)) for p,x in zip(w,nodes)]
  assert sum(L)==1 and sum(v*v/p for v,p in zip(L,w))<=2
  for s in range(m+1):
   assert sum(v*x**s for v,x in zip(L,nodes))==y**s
print("202 exact cardinal norm and polynomial reproduction checks passed.")

