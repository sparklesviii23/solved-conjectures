# Scan block tuples: lower bound for b(G) (profile system infeasible below it) and least beta with the profile system for
# Uhat feasible.  A tuple with  bG_lower >= beta_U_feasible  is a CANDIDATE for failure of Conj 6.2(3) (needs an actual
# partition of Uhat with bottoms <= bG_lower); bG is certified exactly when the simple count (facets > faces of size < r)
# shows bG = r.
import sys, itertools, subprocess
from math import prod
PY = sys.executable
rmax, nmax = int(sys.argv[1]), int(sys.argv[2])
for r in range(3, rmax + 1):
    for a in itertools.combinations_with_replacement(range(2, nmax), r):
        if sum(a) > nmax: continue
        facets = prod(a); small = prod(1 + x for x in a) - facets
        bG_is_r = facets > small
        out = subprocess.run([PY, "-I", "profile_lp.py"] + [str(x) for x in a], capture_output=True, text=True).stdout
        bG = bU = None
        for line in out.splitlines():
            if "feasible" in line and "INFEASIBLE" not in line:
                beta = int(line.split("<=")[1].split(":")[0])
                if line.strip().startswith("G"): bG = beta
                else: bU = beta
        flag = "CANDIDATE" if (bG is not None and bU is not None and bU <= bG) else ""
        print(a, "n=%d" % sum(a), "bG(profile)=%s%s" % (bG, " (=r by count)" if bG_is_r else ""), "bU(profile)>=%s" % bU, flag, flush=True)
