# exact-rational check of the sufficient condition p'/s + 1/2 > p'^s  (=> A_{p,s} > p')
# p'^s bounded above via p'^s = p' * p'^(s-1) <= p' * (1 + (s-1)(p'-1)) (Bernoulli, 0<s-1<1)
from fractions import Fraction as F
for p, s in [(F(3),F(101,100)), (F(100),F(11,10)), (F(10),F(11,10)), (F(2),F(11,10)), (F(3,2),F(105,100))]:
    pp = p/(p-1)
    lhs = pp/s + F(1,2)
    rhs_up = pp*(1+(s-1)*(pp-1))
    print(f"p={p} s={s} p'={pp} lhs={float(lhs):.6f} p'^s<= {float(rhs_up):.6f} strict={lhs>rhs_up}")
