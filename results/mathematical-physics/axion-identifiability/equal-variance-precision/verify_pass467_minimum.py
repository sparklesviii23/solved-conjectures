from fractions import Fraction as F
times=0
for c in [F(-1),F(0),F(1,2),F(1)]:
 for j in range(1,9):
  x=F(1,3)**j
  beta=F(19,20); y=c+beta*(x-c)
  a,b=F(2),F(3); A=a/beta; B=b+a*c-A*c
  assert A*y+B==a*x+b and A*c+B==a*c+b
  times+=1
print(f'{times} rational monitor-preserving moment transforms')
