from fractions import Fraction as Q
from itertools import product
# Units of one turn. Three two-edge paths yield the phase values below, up to lifts.
p=(Q(0),Q(1,3),-Q(1,3))
lifts=[(p[0],p[1]+a,p[2]+b) for a,b in product(range(-3,4),repeat=2)]
real_Q=lambda x:(max(x)-min(x))/4
circ=lambda t:min(abs(t-k) for k in range(-2,3))
naive=max(circ(x-y) for x,y in product(p,repeat=2))/4
true=min(map(real_Q,lifts))
assert naive==Q(1,12) and true==Q(1,6)
# Explicit real potentials attaining the lifted radius: center the three path sums, then split over both edges.
mid=(min(p)+max(p))/2
assert max(abs(x-mid)/2 for x in p)==true
for r in range(1,30):
    path=[Q(i,r) for i in range(-2,3)]
    center=(min(path)+max(path))/2
    assert real_Q(path)==max(abs(x-center)/2 for x in path)
print("Exact angular counterexample and 29 amplitude margin checks passed.")
