"""Numerical, seeded epigraph search. Requires NumPy and SciPy."""
from itertools import combinations, permutations
import numpy as np
from scipy.optimize import linprog, minimize
from scipy.spatial import ConvexHull

rng = np.random.default_rng(602)
patterns = {"2K2": ((0, 1), (2, 3)), "P3": ((0, 1), (0, 2)),
            "3K2": ((0, 1), (2, 3), (4, 5))}
pairs8 = list(combinations(range(8), 2))


def reorder(points, missing, pattern):
    used = sorted(set(i for ij in missing for i in ij))
    if len(used) != len({i for pair in pattern for i in pair}):
        return None
    for perm in permutations(used):
        if all(tuple(sorted((perm[i], perm[j]))) in missing for i, j in pattern):
            return points[[*perm, *(i for i in range(len(points)) if i not in used)]]
    return None


def facets(v):
    h = ConvexHull(v)
    return {tuple(np.where(abs(v @ eq[:-1] + eq[-1]) < 1e-8)[0]) for eq in h.equations}


def prepare(v, pattern):
    v = v - v.mean(axis=0)
    v /= np.sqrt(np.mean(np.sum(v*v, axis=1)))
    d = v.shape[1]
    if np.linalg.svd(v, compute_uv=False)[-1] < .02:
        raise ValueError("rank margin")
    for i,j in combinations(range(len(v)), 2):
        other = [k for k in range(len(v)) if k not in (i,j)]
        # Unit infinity-norm exposing functional with a positive vertex gap.
        res = linprog([0.]*d+[-1.], A_ub=np.c_[v[other]-v[i], np.ones(len(other))],
                      b_ub=np.zeros(len(other)), A_eq=[[*list(v[i]-v[j]),0.]],
                      b_eq=[0.], bounds=[(-1,1)]*d+[(0,None)], method="highs")
        assert res.success
        if (i,j) in pattern:
            assert -res.fun < 1e-8
        elif -res.fun <= 1e-5:
            raise ValueError("exposure margin")
    return v


def sample():
    seeds = {(d,k): [] for d in (4,5) for k in patterns}
    for d in (4,5):
        for trial in range(3000):
            v = rng.normal(size=(8,d))
            v /= np.linalg.norm(v, axis=1)[:,None]
            h = ConvexHull(v)
            edges = {tuple(sorted(ij)) for f in h.simplices for ij in combinations(f,2)}
            missing = set(pairs8)-edges
            for name, pat in patterns.items():
                if len(missing)!=len(pat) or len(seeds[d,name])>=2:
                    continue
                w = reorder(v, missing, pat)
                if w is not None:
                    try:
                        seeds[d,name].append(prepare(w,pat))
                    except ValueError:
                        pass
        print("seeds", d, {k:len(seeds[d,k]) for k in patterns}, flush=True)
    return seeds


def optimize(p, q, pat, report_multipliers=False):
    n, d = p.shape
    e = q.shape[1]
    i,j = np.array([ij for ij in combinations(range(n),2) if ij not in pat]).T
    ep, eq = (p[i]-p[j])**2, (q[i]-q[j])**2
    # Variables are positive diagonal squared scales, x in base P coordinates,
    # barycentric weights of y, and epigraph height.
    def parts(z):
        return np.split(z[:-1], [d,d+e,2*d+e])
    def slack(z):
        a,b,x,w = parts(z)
        return np.r_[ep@a-eq@b, z[-1]-(p-x)**2@a+(q-w@q)**2@b]
    def jac(z):
        a,b,x,w = parts(z)
        px, qy = p-x, q-w@q
        top = np.c_[ep,-eq,np.zeros((len(i),d+n+1))]
        bot = np.c_[-px**2,qy**2,2*px*a,-2*(qy*b)@q.T,np.ones(n)]
        return np.r_[top,bot]
    qscale = min(1., .9*np.min(ep.sum(axis=1)/eq.sum(axis=1)))
    if qscale < .001:
        return None
    w = np.full(n,1/n)
    z = np.r_[np.ones(d), np.full(e,qscale), np.zeros(d), w, 10.]
    bounds = [(1,1)]+[(.1,4)]*(d-1)+[(.001,4)]*e+[(-3,3)]*d+[(.005,1)]*n+[(None,None)]
    weight_sum = np.r_[np.zeros(2*d+e),np.ones(n),0.]
    res = minimize(lambda v:v[-1], z, jac=lambda v:np.eye(1,len(v),len(v)-1)[0],
                   method="SLSQP", bounds=bounds,
                   constraints=[dict(type="ineq",fun=slack,jac=jac),
                                dict(type="eq",fun=lambda v:weight_sum@v-1,
                                     jac=lambda v:weight_sum)],
                   options=dict(maxiter=250,ftol=1e-10))
    if report_multipliers and hasattr(res, "multipliers"):
        # SLSQP lists the weight-sum equality, edge slacks, then radius slacks.
        edge_duals = res.multipliers[1:1+len(i)]
        print("K7 largest edge multipliers",
              [(int(i[h]), int(j[h]), round(float(edge_duals[h]), 7))
               for h in np.argsort(edge_duals)[-4:][::-1]], flush=True)
    # Repair floating edge slack and recompute the actual epigraph objective.
    a,b,x,w = parts(res.x)
    b = b * min(1.,np.min((ep@a)/(eq@b)))*(1-1e-12)
    w = w/w.sum()
    if min(b)<.001-1e-9 or min(w)<.005-1e-9 or min(ep@a-eq@b)<0:
        return None
    return max((p-x)**2@a-(q-w@q)**2@b)


def main():
    p7 = np.array([[1,0,0,0,0],[-1,0,0,0,0],[0,1,0,0,0],[0,-1,0,0,0],
                   [0,0,1,0,0],[0,0,0,1,0],[0,0,0,0,1]],float)
    q7 = np.array([[1,0,0,0],[-1,0,0,0],[0,1,0,0],[0,-1,0,0],
                   [0,0,1,0],[0,0,0,1],[0,0,-1,-1]],float)
    pat=patterns["2K2"]
    print("K7 5/4",optimize(prepare(p7,pat),prepare(q7,pat),pat,report_multipliers=True),flush=True)
    seeds=sample()
    # Two pyramids over the three-dimensional cross-polytope.
    octa = np.zeros((8,5))
    for axis in range(3):
        octa[2*axis,axis], octa[2*axis+1,axis] = 1,-1
    octa[6,3], octa[7,4] = 1,1
    seeds[5,"3K2"].append(prepare(octa, patterns["3K2"]))
    for name,pat in patterns.items():
        for d in (4,5):
            vals=[]
            for p in seeds[d,name]:
                for q in seeds[4,name]:
                    if d==4 and facets(p)==facets(q):
                        continue
                    val=optimize(p,q,pat)
                    if val is not None:
                        vals.append(float(val))
            print("K8",name,f"{d}/4",len(vals),min(vals,default=None),flush=True)


if __name__=="__main__":
    main()
