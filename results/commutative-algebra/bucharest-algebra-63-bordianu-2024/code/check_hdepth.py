# Replay: python3 -I code/check_hdepth.py code/realize_9.log   (brute-force alpha and Hilbert depth from the generators)
import re, sys
from math import comb
txt=open(sys.argv[1]).read().split('generators of I:')[1].split('\n')[0]
gens=[frozenset(int(v) for v in re.findall(r'x(\d)',g)) for g in txt.split()]
n=9
aI=[0]*(n+1); aS=[0]*(n+1)
for mask in range(1<<n):
    s=frozenset(i+1 for i in range(n) if mask>>i&1)
    if any(g<=s for g in gens): aI[len(s)]+=1
    else: aS[len(s)]+=1
def beta(a,q,k): return sum((-1)**(k-j)*comb(q-j,k-j)*a[j] for j in range(k+1))
def hd(a): return max(q for q in range(n+1) if all(beta(a,q,k)>=0 for k in range(q+1)))
print(len(gens),'gens; alpha S/I',aS,'alpha I',aI,'hdepth S/I',hd(aS),'hdepth I',hd(aI))
