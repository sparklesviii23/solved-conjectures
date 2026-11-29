"""Numerical checks of the transfer-segment bottleneck. Not a proof."""
from itertools import product
import numpy as np

def matrix(boundary, internal):
    all_springs = np.array([boundary[0], *internal, boundary[1]])
    return np.diag(all_springs[1:]+all_springs[:-1]) - np.diag(internal,1) - np.diag(internal,-1)

count = 0
for n,a,b,left_kind in product(range(1,41), [0.11,0.29,0.51,0.78,0.95], [1.,1.4], [0,1]):
    values=[a,b]
    s=[values[(left_kind+i)%2] for i in range(n+1)]
    for typ in ("fixed-free","free-fixed","weak-left-fixed-fixed"):
        if typ=="fixed-free": bounds=s[0],0.
        elif typ=="free-fixed": bounds=0.,s[-1]
        else:
            if left_kind: continue
            bounds=s[0],s[-1]
        lam=np.linalg.eigvalsh(matrix(bounds,s[1:-1]))
        assert sum(2*a+1e-10<l<2*b-1e-10 for l in lam)<=1,(n,a,b,left_kind,typ,lam)
        count += 1
print(f"{count} numerical subchain gap counts passed")
