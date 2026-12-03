from itertools import combinations
from math import gcd
n=0
# A Vandermonde over distinct root-of-unity nodes: the exponent differences
# stay nonzero modulo q, including after a common carrier subtraction.
for q in range(2,15):
 for d in range(1,min(5,q)+1):
  for residues in combinations(range(q),d):
   for r in residues:
    nodes=[(t-r)%q for t in residues]
    assert len(set(nodes))==d and nodes.count(0)==1
    n+=1
# Exact integer lifts for rational normalized coordinates, with interval length d+epsilon.
for q in range(2,20):
 for d in range(1,q+1):
  for u in range(1,37):
   lo=-17
   L=37*d+1
   lifts=[k for k in range(-2,q+2) if lo<u+37*k<lo+L]
   assert len(lifts)>=d and lifts==list(range(lifts[0],lifts[-1]+1))
   n+=1
print(f"{n} exact residue-node and lift-coverage checks")
