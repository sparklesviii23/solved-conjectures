from fractions import Fraction as F
times=0
for m in range(1,21):
 for b in (F(2),F(3)):
  for g in (F(1),F(2),F(3)):
   for i in [F(0),F(1,4),F(1,2),F(1)]:
    d=F(1,20*m)
    a=F(2)
    x=(g*i+d)/(g+d)
    assert b+a*g == b-a*d+a*(g+d)
    assert b+a*g*i == b-a*d+a*(g+d)*x
    times+=1
print(f'{times} rational exact-rate identities')
