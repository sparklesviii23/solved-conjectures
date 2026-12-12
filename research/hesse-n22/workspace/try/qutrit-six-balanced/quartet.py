"""Pool four distinct contacts at six equal weights, with the extra rank condition."""
import uniform as un
import pool,fit,four,quartic,minors,solver
from fit import *
import os,sys
def extra(d):
    x=tuple(four.edge(four.eg(i,j)+four.eg(j,k)+four.eg(k,i))
            for J in four.combinations(four.V4,3) for i,j,k in [J,J[::-1]])
    for q,h in four.mons(d-3):
        if not any(h):yield 'D',[(1,(-1,-1,four.edge(q+y))) for y in x]
        if len(q)>=d-3:continue
        for a,b in four.product(range(4),repeat=2):
            if tuple(h[i]+int(i==a)-int(i==b) for i in range(4))==(0,0,0,0):
                yield 'K',[(1,(a,b,four.edge(q+y))) for y in x]
def setup(opt=1):
    os.environ.setdefault("UNIT","2");os.environ.setdefault("MINORS","1")
    if opt:
        rels=four.rels
        def combine(d):
            yield from rels(d)
            yield from extra(d)
        four.rels=combine
    if opt>=2:
        f=minors.factors
        def extended(kind,count):
            for sub,L in f(kind,count):
                yield sub,L
                if len(sub)==3:yield sub,tuple(((-1)**len(x)*s,x) for s,x in L)
        minors.factors=extended
    engine=pool.setup()
    gm=quartic.gram
    def rep(D,inc,alpha,m,a,b,c,k=0):
        yield from un.gram(alpha,a,b,c)
    quartic.gram=rep
    # Substitute before fields() sums over the stabilizer of the exponent.
    import collapse,kernels
    old=collapse.contract
    def specialize(term):
        e,i,H=term
        return ZERO,i,H*(F(3,2)**sum(e))
    def contract(*args):
        for term in old(*args):yield specialize(term)
    collapse.contract=contract
    image=kernels.image
    kernels.image=lambda key:specialize(image(key))
    return engine
if __name__=="__main__":
    v,d,a,b,c=sys.argv[1:]
    eng=setup(int(os.getenv('COMPLEMENT',2)))
    eng.fit(int(d),0,float(v),.4,int(a),int(b),int(c))
