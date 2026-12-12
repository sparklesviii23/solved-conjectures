"""A pure dual cost at F, and m ordinary contacts. Floating-point discovery."""
from together import *
import raw
from words import *
from contract import move,unit,rank3
from functools import lru_cache as cache
import inspect
M=int(os.getenv("OTHERS","4"))
F=M
assert M+1<=N
# k0: ordinary cost marked at 0. k1: scalar F cost. Remaining modes enforce
# joint balance for three ordinary labels (2/3), and F,0,1 (4/5/6).
keep=[1,0,3,3,2,2,2]
sym=[[(0,)],[()],list(itertools.permutations(range(3))),[(0,1,2),(0,2,1)],[(0,1),(1,0)],[(0,1)],[(0,1),(1,0)]]
@cache(None)
def permutations(k,used):
    l=keep[k]
    out=[]
    for f in sym[k]:
        for q in itertools.permutations(range(l,l+len(used))):
            p=list(range(N))+[-1]
            p[:l]=f
            for i,j in zip(used,q):p[i]=j
            out.append(p)
    return out
@cache(None)
def reduced(k,e,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    c=counts(m)
    l=keep[k]
    used=tuple(i for i in range(l,M) if e[i] or c[i])
    z=next((i for i in used if e[i]==1 and c[i]==1 and ((i,F) in x or (F,i) in x)),None)
    if z is None:
        if k in (0,2,4):
            rel=rank3(m)
            if rel:
                out={}
                terms,d=rel
                for n,t in terms:push(out,reduced(k,e,n),Q(t,d))
                return out
        best=min((move(e,p),*change(t,p)) for p in permutations(k,used) for t in (m,star(m)))
        return {(k,*best):Q(1)}
    free=M-l-len(used)+1
    ans={}
    other=tuple(i for i in range(l))+tuple(i for i in used if i!=z)
    p=list(range(N))+[-1];p[z]=F
    q=list(e);q[z]=0;q=tuple(q)
    push(ans,reduced(k,q,unit(change(m,p))),Q(3,free))
    for j in other:
        p[z]=j
        push(ans,reduced(k,move(e,p),unit(change(m,p))),Q(-1,free))
    return ans
@cache(None)
def emit(mode,i,j,m,e,al,special=True):
    d={}
    t,H=trace(m);H=unit(H)
    def add(k,g,mark,c):
        if not mark:push(d,reduced(k,e,g),c)
        else:
            assert mark!=F
            p=list(range(N))+[-1];p[0],p[mark]=mark,0
            push(d,reduced(k,move(e,p),change(g,p)),c)
    def cost(h,g,z):
        if h==F:
            a,b,x=g
            if a!=-1:g=unit(canon(-1,-1,x+((F,a),(b,F))))
            add(1,g,0,z)
        else:add(0,g,h,z)
    if mode=='S':cost(i,m,1)
    if mode=='R':
        assert m[0]==-1
        cost(i,m,1);cost(j,m,-al/(1-2*al))
    if mode=='B':
        cost(j,m,1);cost(i,m,-1)
        cost(i,H,(1-2*al)*t);cost(j,H,-al*t)
    if mode=='T':
        cost(i,m,1);cost(i,H,-al*t)
        if special:
            add(4,m,0,1);add(4,H,0,Q(-t,3))
            if i==F:add(6,H,0,-2*t)
            else:
                add(6,H,0,t)
                add(5,H,i,t);add(5,H,1-i,-t)
        else:
            add(2,m,0,1);add(2,H,0,Q(-t,3))
            for r in range(3):add(3,H,r,t*(2 if i==r else -1))
    return d
def place(mapping,e):
    y=[0]*N
    for i,z in enumerate(e):y[mapping[i]]+=z
    assert y[F]==0
    return tuple(y)
def spec3(d,extra):
    def equal(C):
        for i,j in itertools.permutations(range(3),2):
            c=[i,j]
            g=[p for p in m.perms if all(C[k]==C[p[k]] for k in range(3))]
            if min((p[i],p[j]) for p in g)==(i,j):yield i,j
    for v in [(0,1,F),(0,1,2)]:
        isf=v[-1]==F
        for e,k in [((0,0,0),d if isf else extra),((1,1,0),d),((1,0,0),extra),((1,1,1),d),((2,1,0),extra),((2,0,0),extra),((2,1,1),extra)]:
            if not k or (isf and e[2]):continue
            co=tuple(e[i] if j!=F else -1 for i,j in enumerate(v))
            for mode,i,j in m.orbits(co):
                yield v,mode,i,j,e,k,isf
def slot(v):return tuple(v)+(-1,)*(N-len(v)+1)
def grams(a,b,al):
    for v,mode,i,j,e,k,sp in spec3(a,b):
        z=slot(v);q=place(v,e)
        for bi,n,ops in sdp.wt.raw(k,mode=='R'):
            cols=[]
            for H in ops:
                r={}
                for c,t in words(H):
                    push(r,emit(mode,v[i],v[j],unit(change(t,z)),q,al,sp),c)
                cols.append(r)
            yield (mode,v,i,j,e,bi),n,cols
def caprow(H,v,e,i):
    q=place(v,e);z=slot(v)
    y={}
    for c,t in words(H):
        r,w=trace(t)
        push(y,emit("S",i,0,unit(change(w,z)),q,0),3*r*c)
        a,b,x=change(t,z)
        for j in range(M):
            g=unit(canon(-1,-1,x+(((b,j),(j,a)) if a>=0 else ())))
            h=list(q);h[j]+=1
            push(y,emit("S",i,0,g,tuple(h),0),-c)
    return y
def cap(a):
    for v in ((0,1,F),(0,1,2)):
        for e in [(0,0,0),(1,1,0),(1,0,0)]+([] if F in v else [(1,1,1)]):
            for i in [F,0]+([1] if e[0]!=e[1] else []):
                for bi,n,ops in sdp.wt.raw(a,False):
                    yield ("cap",v,e,i,bi),n,[caprow(H,v,e,i) for H in ops]
def sequence(a,b,c,al):
    yield ('target',),0,[reduced(1,Z,I)]
    yield from grams(a,b,al)
    if c:yield from cap(c)
def run(a,b,c):
    al=(1-Q(os.getenv('VIS','.79313')))/3
    P=sdp.wt.info(sequence(a,b,c,al))
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=='__main__':run(*map(int,sys.argv[1:4]))
