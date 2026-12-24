# Print one integer solution of the profile system (see profile_lp.py) for Uhat with bottoms <= beta.
# Usage: python -I profile_sol.py beta a1 ... ar
import sys, itertools
from math import comb, prod
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
beta = int(sys.argv[1]); a = [int(x) for x in sys.argv[2:]]
profiles = list(itertools.product(*[range(ai + 1) for ai in a]))
inU = lambda x: any(xi >= 2 for xi in x)
P = [x for x in profiles if inU(x)]; idx = {x: i for i, x in enumerate(P)}
var = [(f, g) for f in P if sum(f) <= beta for g in P if all(fi <= gi for fi, gi in zip(f, g))]
A = np.zeros((len(P), len(var)))
for j, (f, g) in enumerate(var):
    for x in itertools.product(*[range(fi, gi + 1) for fi, gi in zip(f, g)]):
        A[idx[x], j] += prod(comb(gi - fi, xi - fi) for fi, gi, xi in zip(f, g, x))
b = np.array([prod(comb(ai, xi) for ai, xi in zip(a, x)) for x in P], dtype=float)
# prefer few intervals with large tops: minimise number of intervals
res = milp(c=np.ones(len(var)), constraints=LinearConstraint(A, b, b), integrality=np.ones(len(var)), bounds=Bounds(0, np.inf), options={"time_limit": 300})
print("status", res.status, "intervals", None if res.x is None else int(round(res.x.sum())))
if res.x is not None:
    for j, v in enumerate(res.x):
        if round(v) > 0: print(" %4d x  bottom %s  top %s" % (round(v), var[j][0], var[j][1]))
