"""Monomial weights on four slots with arbitrary missing factors."""
import spherical,fit,pool,kernels,four,split,collapse,sdp,solver,quartic
from moment3 import *
import os,sys,functools,itertools,math
from four import V4,S4,mon,perm,conj,using,push,tracer,occurs,detterms
def place(e,r):return tuple(e[r.index(j)] for j in V4)
@functools.lru_cache(None)
def key(k,m,e):
    if k==0 and 0 in m[:2]:return None
    p,q=min((place(e,r),perm(m1,r)) for r in S4[k] for m1 in (m,conj(m)))
    return (k,*q,p,None)
def emit(C,kind,m,w,e,al):
    def put(k,j,o,t):
        r=using(j)
        push(C,key(k,perm(o,r),place(e,r)),t)
    t,z=tracer(m)
    if kind=='T':
        put(1,0,m,w);put(1,0,t,-w*z/3)
        for i,k in enumerate([2,-1,-1]):put(2,i,t,k*z*w)
        put(0,0,m,w);put(0,0,t,-w*z*al)
    elif kind=='B':
        put(0,0,t,w*z*(1-2*al));put(0,0,m,-w)
        put(0,1,m,w);put(0,1,t,-w*z*al)
    elif kind=='S':put(0,0,m,w)
    elif kind=='R':put(0,0,m,w);put(0,1,m,-w*al/(1-2*al))
    else:raise ValueError(kind)
def patterns(n):
    return [e for e in itertools.product(range(2),repeat=4) if sum(e)==n]
def generations(kind,es):
    sym=[V4,(0,2,1,3)] if kind=='T' else S4[0] if kind=='S' else [V4,(0,1,3,2)]
    for e in es:
        if e==min(place(e,r) for r in sym):
            yield e
def marked(d,n,alpha):
    for kind,k,gen in four.blocks4(d,0):
        for e in generations(kind,patterns(n)):
            p=(0,2,1,3) if kind=='T' else (0,1,3,2)
            gg=split.project(kind,k,gen) if place(e,p)==e else [[[(1,z)] for z in gen]]
            for g in gg:
                cols=[]
                for a,b1 in enumerate(g):
                    for j,b2 in enumerate(g[:a+1]):
                        C={}
                        for s,y in b2:
                            for m,z in four.pair(k,b1[0][1],y):
                                emit(C,kind,z,len(b1)*s*m*(1+(a!=j)),e,alpha)
                        cols.append(C)
                yield (kind,k,e),len(g),cols
def zeros(d,n):
    for name,l in four.rels(2*d+1):
        for k in range(2 if name=='K' else 3):
            for e in patterns(n):
                C={}
                for s,m in l:push(C,key(k,m,e),s)
                if C:yield C
def contract(h,z):
    k,a,b,x,e,_=h
    m=(a,b,x)
    others=tuple(i for i in V4 if i!=z)
    v={j:i for i,j in enumerate(others)}
    count=occurs(m)[z];assert count<=e[z]
    w=tuple(e[i] for i in others)
    if e[z]==0:
        yield w,0,collapse.convert(m,v)*(N-3)
    else:
        yield w,0,collapse.convert(collapse.raw_contract(m,z) if count else m,v)*(3 if count else 9)
        for i,f in zip(others,[U,V,W]):
            yield add(w,f),0,collapse.convert(collapse.sub(m,z,i),v)*(-1)
def image(h,z):
    k=h[0]
    if k==0:return writefields(fields((e,i,H*(-1)) for e,i,H in contract(h,z)))
    assert z==3 and k in (1,2)
    out={}
    for e,i,H in contract(h,z):
        if k==1:H=H-I*(H.tr()*F(1,3))
        else:
            assert not H.B
            H=H*F(1,9)
        for u,r in mapto(e):
            if u not in out:out[u]=box()
            T=out[u][0][0]
            T[r[0]]=T[r[0]]-H.perm(r)
    return writefields(out)
def joint(d,n,alpha,verbose=1,extra=()):
    gram=list(marked(d,n,alpha))
    zero=[]
    seen=set()
    for col in zeros(d,n):
        c=tuple(sorted(col.items()))
        if c in seen:continue
        seen.update((c,tuple((a,-b) for a,b in c)));zero.append(col)
    ids=set(z for _,_,cols in gram for col in cols for z in col).union(*(set(C) for C in zero))
    op=[]
    ids.update(k for C in extra for k in C)
    for h in sorted(ids):
        k,a,b,x,e,_=h
        count=occurs((a,b,x))
        for z in ((1,2,3) if k==0 else (3,)):
            if count[z]<=e[z]:op.append(({h:1},image(h,z)))
    if verbose:print('marked',d,n,len(gram),sum(len(C) for _,_,C in gram),len(ids),len(zero),len(op),flush=True)
    return gram,zero,op
def run(v,d,a,b,c,config):
    engine=spherical.setup() if os.getenv("ANG") else pool.setup()
    for e in (fit.U4,fit.U3,fit.U3V,fit.U2V2):
        if e not in E:E.append(e)
    alpha=(1-v)/3
    links=[]
    if os.getenv('RANK4'):
        assert N==6 and all(config)
        links=list(rank4(int(os.environ["RANK4"])))
        print('rank4',len(links))
    shared=[joint(dd,n,alpha,extra=[w[n] for w in links]) for n,dd in enumerate(config) if dd]
    if d:shared.append(engine.add4(d,0,alpha,.4,1/alpha-2))
    sig=0
    def three():
        nonlocal sig
        for _ in links:yield 0,0,[{}]
        for g,zero,op in shared:
            sig+=len(zero)+len(op)
            for _ in zero:yield 0,0,[{}]
            for _,C in op:yield 1,0,[C]
        yield from quartic.gram(2,0,alpha,.4,a,b,c,2)
    B=sdp.wt.info(three())
    P=[];start=0
    for l,(g,zero,op) in enumerate(shared):
        def fourfold():
            for y in links:yield 0,0,[y[l] if l<4 else {}]
            for _ in range(start):yield 0,0,[{}]
            for y in zero:yield 0,0,[y]
            for C,_ in op:yield 1,0,[C]
            for _ in range(B[0].shape[1]-start-len(zero)-len(op)-len(links)):yield 0,0,[{}]
            yield from g
        P.append(sdp.wt.info(fourfold()))
        start+=len(zero)+len(op)
    P.append(B)
    solver.solve(P,int(os.getenv("IT",50)),float(os.getenv("TOL",2e-8)))
def rank4(p):
    # det(3I-sum u_i P_i) vanishes on any four of six contacts.
    seen=set()
    for x,ch in four.mons(p):
        for a,b in [(-1,-1)]+[(r,s) for r in V4 for s in V4]:
            if any(v+(i==a)-(i==b) for i,v in enumerate(ch)):continue
            for k in ([0,1,2] if a<0 else [0,1]):
                h=key(k,(a,b,x),(0,)*4)
                if h is None or h in seen:continue
                seen.add(h)
                m=occurs((a,b,x))
                if any(m[z]==0 for z in range(int(k!=1),4)):continue
                row=[]
                for d in range(4):
                    C={}
                    for e in patterns(d):
                        subset=tuple(i for i,j in enumerate(e) if j)
                        for s,y in detterms(subset,subset):
                            push(C,key(k,mon(a,b,x+y),e),(-1)**d*3**(3-d)*s)
                    row.append(C)
                yield row

if __name__=='__main__':
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    if sys.argv[1]=='size':
        for d in (2,3):
            for n in range(4):joint(d,n,.07)
    else:run(float(sys.argv[1]),*map(int,sys.argv[2:6]),list(map(int,sys.argv[6])))
