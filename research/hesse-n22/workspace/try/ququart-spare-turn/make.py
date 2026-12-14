"""Generate full candidate set. Validate each individual table before retention."""
import sys,os
from pathlib import Path
from fractions import Fraction as F
from cover import run
v=sys.argv[1]
dst=Path(sys.argv[2])
dst.mkdir(parents=True,exist_ok=True)
target=sys.argv[3]
parts={'low':[(34,44,4,5),(44,52,4,5),(52,58,5,6),(58,62,6,8)],
'mid':[(i,i+2,6,8) for i in [62,64,66,68,70,72,74]],
'top':[(76,80,6,8),(80,88,6,8),(88,100,6,8)]}
def build(a,b,k,g):
    f=dst/f'{a.numerator}-{a.denominator}_{b.numerator}-{b.denominator}.json'
    if f.exists():return
    for ns,np in dict.fromkeys([(k,g),(6,8),(7,8),(6,10)]):
        if run(v,a,b,ns,np,dst):return
    if b-a<F(1,100):raise ArithmeticError((v,a,b))
    h=(a+b)/2
    build(a,h,6,8);build(h,b,6,8)
for group in target.split(','):
    for a,b,k,g in parts[group]:build(F(a,100),F(b,100),k,g)
