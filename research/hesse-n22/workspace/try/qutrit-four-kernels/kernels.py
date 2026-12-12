"""Matrix squares across all neighbors of an ordered pair, and frame contraction."""
import fit
import four,split,collapse
from fractions import Fraction as F
import os,sys
def sample_groups(k,d,sl,mask):
    # filter 4-ray generators to the first three labels
    for gens in four.generator(k,d,sl):
        g=[]
        for a,x in gens:
            if 3 in a or any(i//4==3 or i%4==3 for i in x):continue
            u=four.charge(x);t=u[2]+(1 if k=='col' else -1)*(2 in a)
            if t not in mask:continue
            g.append((a,x))
        if g:yield t,g
def other(g):
    a,x=g
    r=four.P4x[0,1,3,2]
    return tuple(3 if j==2 else j for j in a),four.edge(r[i] for i in x)
def diagonal(C,cat,kind,m,w,al):
    def one(j,g,z):
        if j:g=four.perm(g,(1,0,2,3))
        if 0 not in g[:2]:four.push(C,(cat,*min(g,four.conj(g))),z)
    h,r=four.tracer(m)
    if kind=='S':one(0,m,w)
    if kind=='B':
        one(0,h,w*r*(1-2*al));one(0,m,-w)
        one(1,m,w);one(1,h,-w*r*al)
    if kind=='R':one(0,m,w);one(1,m,-w*al/(1-2*al))
def generators(d,al,low,hi):
    level=int(os.getenv("UNIT",1))
    for kind in os.getenv('KER','SBR'):
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            for e,gen in sample_groups(k,d,level,[0,1]):
                cols=[]
                for j,b in enumerate(gen):
                    for i,c in enumerate(gen[:j+1]):
                        C={}
                        f=1+(i!=j)
                        for s,m in four.pair(k,b,c):
                            if e:diagonal(C,5,kind,m,s*f,al)
                            diagonal(C,4,kind,m,s*f*(-1/3 if e else 1),al)
                        for s,(a0,a1,x) in four.pair(k,b,other(c)):
                            m=four.mon(a0,a1,x+four.eg(2,3) if e else x)
                            four.occurs(m)
                            four.emit(C,kind,m,s*f*(-1/3 if e else 1),al,low,hi)
                        cols.append(C)
                yield (kind,k,e),len(gen),cols
def image(k):
    t,a,b,x=k
    return ((1,1,2) if t==4 else (1,1,1)),0,collapse.convert((a,b,x),[0,1,2])*(-1)
def setup():
    import fit as engine
    from fit import writefields,fields
    gm=four.qgram;old=engine.add4
    def new(d,inc,alpha,m,top):
        yield from gm(d,inc,alpha,m,top)
        yield from generators(d,alpha,m,top)
    four.qgram=new
    def add(d,inc,alpha,m,top):
        gram,zero,op=old(d,inc,alpha,m,top)
        tags=sorted(set(z for _,_,cols in gram for col in cols for z in col if z[0] in (4,5)))
        print('extra rows',len(tags),flush=True)
        for k in tags:
            op.append(({k:1},writefields(fields([image(k)]))))
        return gram,zero,op
    engine.add4=add
    return engine
if __name__=='__main__':
    if len(sys.argv)==2:
        L=list(generators(int(sys.argv[1]),1/12,.4,4))
        from collections import Counter
        print(len(L),max(n for _,n,z in L),sum(len(z) for _,n,z in L),Counter(k[0] for k in set(h for _,_,c in L for t in c for h in t)))
    else:
        if os.getenv("MINORS"):import minors
        engine=setup()
        engine.fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
