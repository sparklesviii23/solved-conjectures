from fractions import Fraction as F
n=0
for m in range(2,501):
 p={k:F(m-abs(k),m*m) for k in range(1-m,m)}
 assert sum(p.values())==1 and sum(k*v for k,v in p.items())==0
 assert sum(k*k*v for k,v in p.items())==F(m*m-1,6)
 n+=3
print(f"{n} exact peak coefficient identities")
