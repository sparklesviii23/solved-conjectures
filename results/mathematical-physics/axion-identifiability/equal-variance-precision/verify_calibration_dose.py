from fractions import Fraction as Q
checks=0
for a in range(1,13):
 for b in range(1,13):
  T=Q(37,3)
  s=T*a/(a+b);c=T*b/(a+b)
  assert Q(a*a,s)+Q(b*b,c)==Q((a+b)**2,T)
  for j in range(1,11):
   q=Q(j,11);S=T*q;C=T*(1-q)
   lhs=Q(a*a,S)+Q(b*b,C)-Q((a+b)**2,T)
   rhs=(a*C-b*S)**2/(T*S*C)
   assert lhs==rhs>=0
   checks+=1
print(f'{checks} exact calibration/science dose proxy checks')
