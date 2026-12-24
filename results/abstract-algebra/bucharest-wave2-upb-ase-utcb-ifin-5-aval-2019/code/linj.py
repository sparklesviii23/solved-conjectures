# L(t) = union over internal nodes u of the clique on {min(leaves(c)) : c child of u}. Test injectivity.
import sys
exec(open('free.py').read().split("cnt=[0]")[0].replace("n=int(sys.argv[1]); kmax=int(sys.argv[2])","n=int(sys.argv[1]); kmax=int(sys.argv[2])"))
import itertools
def leaves(t): return (t,) if not isinstance(t,frozenset) else tuple(x for c in t for x in leaves(c))
def L(t):
    if not isinstance(t,frozenset): return frozenset()
    mins=[min(leaves(c)) for c in t]
    E=set(frozenset(e) for e in itertools.combinations(mins,2))
    for c in t: E|=L(c)
    return frozenset(E)
for k in range(1,kmax+1):
    m=1+k*(n-1); T=list(trees(range(m),k)); S={}
    coll=0
    for t in T:
        g=L(t)
        if g in S: coll+=1
        S[g]=t
    print(f'n={n} arity {m}: trees {len(T)}, distinct L(t) {len(S)}, collisions {coll}',flush=True)
