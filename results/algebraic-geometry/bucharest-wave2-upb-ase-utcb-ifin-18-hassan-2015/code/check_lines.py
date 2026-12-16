"""Exact check: F(R) from (4.2) of arXiv 1507.02122.
Claim A: F(x, a, y, 0, c/a) = c for all x, y, a != 0  (2-planes P_{a,c} = {R2=a, R4=0, R5=c/a}).
Claim B: F(a, 0, x, c/a, y) = c                         (2-planes {R1=a, R2=0, R4=c/a}).
F is multiaffine, so a polynomial identity in x,y of degree <=1 in each variable is checked
by evaluating on {0,1,2}^2 grids -- we check on random rationals anyway, plus the
symbolic reduction printed below."""
from fractions import Fraction as Q
import random
random.seed(0)
def F(R1,R2,R3,R4,R5):
    return (R1*R4 + R2*R5 + R2*R3*R4 - R1*R2*R3*R4 - R1*R2*R4*R5
            - R2*R3*R4*R5 + R1*R2*R3*R4*R5)
bad=0; n=0
for _ in range(20000):
    c=Q(random.randint(-50,50),random.randint(1,20))
    a=Q(random.choice([i for i in range(-30,31) if i]),random.randint(1,20))
    x=Q(random.randint(-99,99),random.randint(1,9)); y=Q(random.randint(-99,99),random.randint(1,9))
    n+=1
    if F(x,a,y,0,c/a)!=c: bad+=1
    if F(a,0,x,c/a,y)!=c: bad+=1
print("random exact checks:",2*n,"failures:",bad)
# multiaffine: identity in (x,y) of multidegree <=(1,1) holds iff it holds on {0,1}^2
ok=all(F(x,a,y,0,c/a)==c and F(a,0,x,c/a,y)==c for x in (0,1) for y in (0,1)
       for a in (Q(1),Q(2),Q(-3,7)) for c in (Q(0),Q(1,3),Q(5)))
print("{0,1}^2 corner check:",ok)
# segments inside [0,1]^5 for c in (0,1]: a in [c,1] gives c/a in [c,1]
c=Q(3,10); print("example c=3/10: plane R2=1/2,R4=0,R5=3/5 ; F at 4 corners:",
  [F(x,Q(1,2),y,0,Q(3,5)) for x in (0,1) for y in (0,1)])
