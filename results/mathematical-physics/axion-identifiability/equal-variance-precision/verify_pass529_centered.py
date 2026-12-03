from fractions import Fraction as F
n=0
for u in range(1,30):
 for v in range(u+1,36):
  t=F(u,v)
  a={0:F(1),-1:-t}; b={0:F(1),1:t}
  c={j:sum(x*b.get(j-i,0) for i,x in a.items())/(1-t*t) for j in [-1,0,1]}
  assert c[0]==1 and c[-1]+c[1]==0
  n+=1
for d in range(1,12):
 for x in range(d+1,14):
  s=F(x,d); L=s.numerator//s.denominator+2
  old=5*((s.numerator+s.denominator-1)//s.denominator+2)+2*((s.numerator+s.denominator-1)//s.denominator)+3
  assert 4*L+2*s<old
  n+=1
print(f"{n} exact centered-source and exponent checks")
