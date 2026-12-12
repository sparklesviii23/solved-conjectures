"""A distinguished resolving weight and three other distinct contacts."""
import base as b0, four, collapse,kernels
from base import *
from four import S4,V4,perm,mon,push,conj,tracer,occurs
@functools.lru_cache(None)
def key(k,i,z,m):
    if k==0 and i in m[:2]:return None
    return min((k,r[i] if i>=0 else -1,r[z] if z>=0 else -1,*perm(q,r)) for q in (m,conj(m)) for r in S4[0])
def emit(C,kind,i,j,m,w,al,dt=0):
    def cost(idx,g,x):
        if not dt:push(C,key(0,idx,-1,g),x)
        elif idx not in g[:2]:push(C,(dt,idx,-1,*min(g,conj(g))),x)
    t,z=tracer(m)
    if kind=='T':
        assert not dt
        push(C,key(1,-1,j,m),w)
        push(C,key(1,-1,j,t),-w*z/3)
        for h in V4:
            if h!=j:push(C,key(2,h,j,t),(3*(i==h)-1)*z*w)
        cost(i,m,w);cost(i,t,-w*z*al)
    elif kind=='B':
        cost(i,t,w*z*(1-2*al));cost(i,m,-w)
        cost(j,m,w);cost(j,t,-w*z*al)
    elif kind=='S':cost(i,m,w)
    elif kind=='R':cost(i,m,w);cost(j,m,-w*al/(1-2*al))
    else:raise ValueError(kind)
def choices(kind):
    if kind=='T':return [(0,3),(1,3),(1,0)]
    if kind=='S':return [(0,-1),(1,-1)]
    return [(0,1),(1,0),(1,2)]
def gram4(d,al):
    for kind,k,g in four.blocks4(d,0):
        for i,j in choices(kind):
            cols=[]
            for a,x in enumerate(g):
                for b,y in enumerate(g[:a+1]):
                    C={}
                    for m,z in four.pair(k,x,y):
                        emit(C,kind,i,j,z,m*(1+(a!=b)),al)
                    cols.append(C)
            yield (kind,i,j,k),len(g),cols
def conditional(d,al):
    for kind in os.getenv('KER','SBR'):
        for k in (['sca'] if kind=='R' else ['col','nor','sca']):
            for e,gen in kernels.sample_groups(k,d,int(os.getenv('UNIT',2)),[0,1]):
                for i,j in [(0,1),(1,0)]:
                    cols=[]
                    for t,b in enumerate(gen):
                        for l,c in enumerate(gen[:t+1]):
                            C={}
                            f=1+(l!=t)
                            for s,m in four.pair(k,b,c):
                                if e:emit(C,kind,i,j,m,s*f,al,5)
                                emit(C,kind,i,j,m,s*f*(-1/3 if e else 1),al,4)
                            for s,(x,y,z) in four.pair(k,b,kernels.other(c)):
                                m=mon(x,y,z+four.eg(2,3) if e else z)
                                emit(C,kind,i,j,m,s*f*(-1/3 if e else 1),al)
                            cols.append(C)
                    yield (kind,i,j,k,e),len(gen),cols
def zeros(d):
    seen=set()
    for name,l in four.rels(2*d+1):
        for k,p in [(0,[(0,-1),(1,-1)]),(1,[(-1,0),(-1,3)]),(2,choices('T') if name=='D' else [])]:
            for i,j in p:
                C={}
                for s,m in l:push(C,key(k,i,j,m),s)
                if not C:continue
                t=tuple(sorted(C.items()))
                if t in seen:continue
                seen.update((t,tuple((a,-b) for a,b in t)))
                yield C
def contract(h,z,r):
    k,i,j,a,b,x=h
    m=(a,b,x)
    if k in (4,5):
        yield (0,1,2 if k==4 else 1),i,collapse.convert(m,[0,1,2])
        return
    others=tuple(q for q in V4 if q!=z)
    v={p:q for q,p in enumerate(others)}
    count=occurs(m)[z];assert count<2 and z!=0
    mark=v[i] if i!=-1 else 0
    yield vw,mark,collapse.convert(collapse.raw_contract(m,z) if count else m,v)*(3 if count else 9)
    for t,f in zip(others,[ZERO,V,W]):
        yield add(vw,f),mark,collapse.convert(collapse.sub(m,z,t),v)*(-r if t==0 else -1)
def image(h,z,r):
    k=h[0]
    if k in (0,4,5):return writefields(fields((e,i,H*(-1)) for e,i,H in contract(h,z,r)))
    assert z==h[2] and k in (1,2)
    out={}
    for e,i,H in contract(h,z,r):
        if k==1:H=H-I*(H.tr()*F(1,3))
        else:
            assert not H.B
            H=H*F(1,9)
        for u,t in anchored(e):
            if u not in out:out[u]=box()
            T=out[u][0][0]
            T[t[i]]=T[t[i]]-H.perm(t)
    return writefields(out)
def joint(d,r,alpha):
    gr=list(gram4(d,alpha))+list(conditional(d,alpha))
    zero=list(zeros(d))
    ids=set(z for _,_,cols in gr for col in cols for z in col).union(*(set(C) for C in zero))
    op=[]
    for h in sorted(ids):
        k,i,j,a,b,x=h
        if k in (4,5):op.append(({h:1},image(h,-1,r)));continue
        count=occurs((a,b,x))
        for z in ((1,2,3) if k==0 else (j,)):
            if z and z!=i and count[z]<2:op.append(({h:1},image(h,z,r)))
    print('four',d,len(gr),sum(len(C) for _,_,C in gr),len(ids),len(zero),len(op),flush=True)
    return gr,zero,op
def run(v,d,r,l,h,a,b,c):
    setup()
    alpha=(1-v)/3
    g,zero,op=joint(d,r,alpha)
    def three():
        for _ in zero:yield 0,0,[{}]
        for _,C in op:yield 1,0,[C]
        yield from b0.gram(r,l,h,a,b,c,alpha)
    B=sdp.wt.info(three())
    def fourfold():
        for y in zero:yield 0,0,[y]
        for C,_ in op:yield 1,0,[C]
        for _ in range(B[0].shape[1]-len(zero)-len(op)):yield 0,0,[{}]
        yield from g
    P=[sdp.wt.info(fourfold()),B]
    solver.solve(P,int(os.getenv("IT",50)),float(os.getenv("TOL",2e-8)))
if __name__=='__main__':
    v,d,r=sys.argv[1:4];r=F(r)
    run(float(v),int(d),r,F(os.getenv('LO',0)),F(os.getenv('HI',r)),*map(int,sys.argv[4:]))
