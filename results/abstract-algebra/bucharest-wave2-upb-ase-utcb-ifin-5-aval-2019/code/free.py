# Replay: python3 -I free.py n kmax
# Graph insertion operad G (Aval-Giraudo-Karaboghossian-Tanasa, eq. (12)):
#   g1 o_p g2 = sum_{f: N(p) -> V2} (g1 - p) + {{v,f(v)} : v in N(p)} + g2.
# Free operad on one symmetric n-ary generator: rooted trees, internal nodes with exactly n
# unordered children, leaves labelled. Map each tree to G (generator -> complete graph K_n) and
# test linear independence of the images in each arity 1+k(n-1).
import sys, itertools
from fractions import Fraction
n=int(sys.argv[1]); kmax=int(sys.argv[2])
def compose(vec1,p,vec2,V2):
    out={}
    for g1,c1 in vec1.items():
        nb=[ next(iter(e-{p})) for e in g1 if p in e]
        base=frozenset(e for e in g1 if p not in e)
        for g2,c2 in vec2.items():
            for f in itertools.product(V2,repeat=len(nb)):
                g=set(base)|set(g2)
                for v,w in zip(nb,f): g.add(frozenset((v,w)))
                g=frozenset(g)
                out[g]=out.get(g,0)+c1*c2
    return {g:c for g,c in out.items() if c}
def complete(verts):
    return {frozenset(frozenset(e) for e in itertools.combinations(verts,2)):1}
# trees: leaf = label (int); internal = frozenset of n children (multiset impossible since leaves distinct)
def trees(labels,k):
    """all trees with k internal nodes on the given label set (|labels| = 1 + k(n-1))"""
    labels=tuple(sorted(labels))
    if k==0:
        if len(labels)==1: yield labels[0]
        return
    # root: partition labels into n blocks, block i gets k_i internal nodes, sum k_i = k-1
    first=labels[0]
    def parts(rem,nblocks,kleft):
        if nblocks==0:
            if not rem and kleft==0: yield []
            return
        # canonical: next block contains smallest remaining label
        m=rem[0]; rest=rem[1:]
        for ki in range(kleft+1):
            size=1+ki*(n-1)
            for others in itertools.combinations(rest,size-1):
                blk=(m,)+others
                rem2=tuple(x for x in rest if x not in others)
                for tail in parts(rem2,nblocks-1,kleft-ki):
                    yield [(blk,ki)]+tail
    for P in parts(labels,n,k-1):
        for subs in itertools.product(*[list(trees(b,ki)) for b,ki in P]):
            yield frozenset(subs)
cnt=[0]
def image(t):
    if not isinstance(t,frozenset): return ({}, (t,))
    kids=list(t)
    ph=[('p',id(c),i) for i,c in enumerate(kids)]
    vec=complete(ph); leaves=[]
    for c,p in zip(kids,ph):
        if isinstance(c,frozenset):
            v2,L2=image(c)
            vec=compose(vec,p,v2,L2); leaves+=L2
        else:
            vec={frozenset(frozenset(c if x==p else x for x in e) for e in g):co for g,co in vec.items()}
            leaves.append(c)
    return vec, tuple(leaves)
def rank(vecs):
    rows=[dict(v) for v in vecs]; r=0; pivots={}
    basis=[]
    for v in rows:
        v={k:Fraction(c) for k,c in v.items()}
        for key,(bv) in list(pivots.items()):
            if key in v and v[key]!=0:
                f=v[key]/bv[key]
                for kk,cc in bv.items():
                    v[kk]=v.get(kk,0)-f*cc
                    if v[kk]==0: del v[kk]
        if v:
            key=next(iter(v)); pivots[key]=v; r+=1
    return r
for k in range(1,kmax+1):
    m=1+k*(n-1)
    T=list(trees(range(m),k))
    imgs=[image(t)[0] for t in T]
    print(f'n={n} arity {m}: free-operad dimension {len(T)}, rank of images {rank(imgs)}',flush=True)
