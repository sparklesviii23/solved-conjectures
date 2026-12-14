"""Generate full candidate set. Validate each individual table before retention."""
import sys
from pathlib import Path
from fractions import Fraction as F
from cover import run
v=sys.argv[1]
dst=Path(sys.argv[2])
dst.mkdir(parents=True,exist_ok=True)
target=sys.argv[3]
parts={'low':[(37,47,4,5),(47,57,4,5),(57,67,5,6),(67,73,6,8),(73,78,6,8)],
'mid':[(i,i+2,6,8) for i in [78,80,82,84]],
'top':[(86,94,6,8),(94,100,6,8)]}
def build(a,b,k,g):
    for ns,np in [(k,g),(6,8),(7,8)]:
        if run(v,a,b,ns,np,dst):return
    if b-a<F(1,100):raise ArithmeticError((v,a,b))
    h=(a+b)/2
    build(a,h,6,8);build(h,b,6,8)
for group in target.split(','):
    for a,b,k,g in parts[group]:build(F(a,100),F(b,100),k,g)
