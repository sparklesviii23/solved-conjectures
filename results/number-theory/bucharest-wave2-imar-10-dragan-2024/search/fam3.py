import sys, itertools
sys.path.insert(0,'.')
from gen import out, relabel, tri_rect, strong, cart
def lattice_nd(dims, gens):
    V=list(itertools.product(*[range(k) for k in dims])); P=set(V)
    E=[(p,q) for p in V for g in gens for q in [tuple(a+b for a,b in zip(p,g))] if q in P]
    return relabel(V,E)
def kuhn(d): return [g for g in itertools.product([0,1],repeat=d) if any(g)]
def fcc(): return [g for g in itertools.product([-1,0,1],repeat=3) if sum(abs(x) for x in g)==2]
if __name__=="__main__":
    for k in range(2,7): out(f"kuhn3_{k}",*lattice_nd([k]*3,kuhn(3)))
    for k in range(2,5): out(f"kuhn4_{k}",*lattice_nd([k]*4,kuhn(4)))
    for k in range(2,7): out(f"fcc_{k}",*lattice_nd([k]*3,fcc()))
    for k in range(2,6): out(f"kuhn3_{k}x{k}x2",*lattice_nd([k,k,2],kuhn(3)))
    for a in range(2,6):
        for b in range(2,6):
            out(f"tri{a}cartTri{b}",*cart(*tri_rect(a,a),*tri_rect(b,b)))
