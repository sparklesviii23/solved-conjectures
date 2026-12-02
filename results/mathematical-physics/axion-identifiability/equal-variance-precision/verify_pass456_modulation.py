from fractions import Fraction as F
times=0
for r in range(5):
 for w in range(1,11):
  t=F(1,4*(1+w)**r)
  for b in (F(0),F(1,3),F(1)):
   for c in (F(0),F(1,2),F(1)):
    assert (b+t*(1+c)/2)/(1+t*b) >= t/(2*(1+t))
    times+=1
print(f'{times} rational transform-positivity checks')
