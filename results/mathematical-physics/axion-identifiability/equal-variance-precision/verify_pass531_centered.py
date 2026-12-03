from fractions import Fraction as F
from math import factorial
n=0
# w=uniform on [-1,1] used only for the exact even moment algebra, not the proof baseline.
for L in range(1,42,2):
 W=[F(1,(j+1)*factorial(j)) if j%2==0 else F(0) for j in range(L)]
 Q=[F(1)]
 for j in range(1,L):Q.append(-sum(W[k]*Q[j-k] for k in range(1,j+1)))
 for j in range(L):
  assert sum(W[k]*Q[j-k] for k in range(j+1))==int(j==0)
  assert j%2==0 or Q[j]==0
  n+=1
# Exact positivity and constant mass on the middle half-shell.
for m in range(12,201):
 vals=[F(m-k,m*m) for k in range((m+2)//3,(2*m)//3+1)]
 assert 2*sum(vals)>=F(1,6)
 n+=1
for d in range(1,15):
 for a in range(1,25):
  s=F(a,d); L=s.numerator//s.denominator+2
  if L%2==0:L+=1
  assert 1<L-s<=3
  n+=1
print(f"{n} exact centered moment, shell, and exponent checks")
