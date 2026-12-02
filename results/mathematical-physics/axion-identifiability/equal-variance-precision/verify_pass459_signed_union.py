from fractions import Fraction as F
times=0
for M in range(2,30):
 for W in range(1,8):
  A=F(5,3); tail=A/(2*W)
  assert A-W*tail==A/2
  for x in range(1,8):
   w=[F(x)]+[F(1-x,M-1)]*(M-1)
   t=[F(1,M)]*M
   assert sum(a*a/b for a,b in zip(w,t))>=sum(map(abs,w))**2
   times+=1
print(f'{times} rational integral-budget and conditional-variance checks')
