from fractions import Fraction as F
n=0
for L in range(1,34,2):
 for j in range(8):
  for d in range(1,12):
   s=F(L-1)+F(j,d)
   assert L-2-s<=-1 and s-L+1>=0
   assert s+L+1+(s-L+1)==2*s+2
   n+=1
# Exact shell mass lower for the normalized Fejer peak.
for m in range(12,501):
 a=sum(F(2*(m-k),m*m) for k in range((m+2)//3,2*m//3+1))
 assert a>=F(1,6)
 n+=1
print(f"{n} exact scaling and shell checks")
