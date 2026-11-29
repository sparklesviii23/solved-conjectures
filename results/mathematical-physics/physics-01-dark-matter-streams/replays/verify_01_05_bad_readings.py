from itertools import combinations
from math import gcd
from functools import reduce
from fractions import Fraction as Q
import sympy as s

nchecks=0
for k in range(4):
    times=[s.Rational(i, k+7) for i in range(k+7)]
    for J in combinations(times,k+4):
        X=s.Matrix([[t**j for j in range(k+3)]+[t**(2*k+2)+t**(2*k+4)] for t in J])
        assert X.det()!=0
        nchecks+=1
q=[Q(1),Q(2),Q(1),Q(4),Q(1)]
def contrast(J):
    a,b,c=J
    w=[c-b,a-c,b-a]
    d=reduce(gcd,w)
    return reduce(lambda x,y:x*y,(q[j]**(i//d) for j,i in zip(J,w)),Q(1))
assert all(contrast(J)!=1 for J in [(0,1,2),(1,2,3),(2,3,4)])
assert contrast((0,2,4))==1
print(nchecks,"exact nonsingular sample designs plus validated nonconsecutive bad-pole obstruction.")
