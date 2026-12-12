"""Exact six-contact proof for jointly real projections. Python standard library only."""
import gzip,json,sys
from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations,combinations,product
from math import comb
from collections import Counter
if not __debug__:raise RuntimeError('Assertions must be active')
cache=lru_cache(None)
zero=(0,)*6
four=(1,1,1,1,0,0)
diag=(1,1,2,0,0,0)
I=(-1,-1,())
def add(out,key,v):
    if v:
        t=out.get(key,0)+v
        if t:out[key]=t
        else:out.pop(key,None)
def mix(out,h,v):
    if v:
        for t,w in h.items():add(out,t,v*w)
def edge(i,j):return (i,j) if i<=j else (j,i)
def term(i,j,x):
    return (*edge(i,j),tuple(sorted(edge(a,b) for a,b in x if a!=b)))
def apply(m,p):
    i,j,x=m
    return term(p[i],p[j],((p[a],p[b]) for a,b in x))
def transport(e,p):
    h=[0]*6
    for i,j in enumerate(e):h[p[i]]+=j
    return tuple(h)
def degree(m):
    i,j,x=m
    h=[0]*6
    if i>=0:h[i]+=1;h[j]+=1
    for a,b in x:h[a]+=1;h[b]+=1
    return h
def trace(m):
    a,b,x=m
    if a<0:return 3,m
    return 1,term(-1,-1,x+((a,b),))
@cache
def det(rows,cols):
    assert len(set(rows))==len(rows)==len(cols)==len(set(cols))
    ans=[]
    for p in permutations(range(len(rows))):
        inv=sum(p[i]>p[j] for i,j in combinations(range(len(p)),2))
        ans.append(((-1)**inv,tuple(edge(a,cols[j]) for a,j in zip(rows,p) if a!=cols[j])))
    return ans
@cache
def identity(r,c):
    # For |r|=|c|=2, outer product of normals. For size 3, the zero operator.
    ans=[(v,(-1,-1,x)) for v,x in det(r,c)]
    for i,a in enumerate(r):
        for j,b in enumerate(c):
            for v,x in det(r[:i]+r[i+1:],c[:j]+c[j+1:]):
                ans.append((-v*(-1)**(i+j),(b,a,x)))
    return ans
@cache
def triangle(m):
    i,j,x=m
    if i>=0:return None
    h=tuple(sorted({i for g in x for i in g}))
    if len(h)!=3 or not all(g in x for g in combinations(h,2)):return None
    r=list(x)
    for g in combinations(h,2):r.remove(g)
    terms={}
    for v,(i,j,y) in identity(h,h):add(terms,term(i,j,tuple(r)+y),v)
    assert terms.pop(m)==2
    return terms
@cache
def maps(k,used):
    l=1 if k==0 else 3
    if k==0:front=[(0,)]
    elif k==1:front=list(permutations(range(3)))
    else:front=[(0,1,2),(0,2,1)]
    arr=[]
    for f in front:
        for tail in permutations(range(l,l+len(used))):
            p=list(range(6))+[-1]
            p[:l]=f
            for i,j in zip(used,tail):p[i]=j
            arr.append(tuple(p))
    return arr
@cache
def red(k,e,m):
    i,j,x=m
    if k==0 and 0 in (i,j):return {}
    h=degree(m)
    assert all(v%2==0 for v in h)
    l=1 if k==0 else 3
    used=tuple(a for a in range(l,6) if h[a] or e[a])
    for z in used:
        if e[z]!=1 or h[z]>2:continue
        pinned=set(range(l))|set(used)
        pinned.remove(z)
        free=6-len(pinned)
        if h[z]==0:val=6;H=m
        elif i==j==z:val=2;H=(-1,-1,x)
        else:
            val=2
            y=[g for g in x if z not in g]
            neighbors=[a+b-z for a,b in x if z in (a,b)]
            if i==z or j==z:
                H=term(i+j-z,neighbors[0],y)
            else:H=term(i,j,y+[tuple(neighbors)])
        f=list(e);f[z]=0
        out={}
        mix(out,red(k,tuple(f),H),Q(val,free))
        for t in pinned:
            p=list(range(6))+[-1];p[z]=t
            mix(out,red(k,transport(e,p),apply(m,p)),Q(-1,free))
        return out
    rel=triangle(m) if k!=2 else None
    if rel:
        out={}
        for g,v in rel.items():mix(out,red(k,e,g),Q(-v,2))
        return out
    return {min((k,transport(e,p),apply(m,p)) for p in maps(k,used)):1}
def checklist(a,n):
    assert all(type(i)==int and i in range(n) for i in a) and len(a)==len(set(a))
    return tuple(a)
def read(x,n):
    assert all(len(t)==2 and t[0]!=t[1] for t in x)
    return tuple(checklist(t,n) for t in x)
def signed(out,z,relations):
    assert len(z)==len(relations)+1 and all(type(v)==int for v in z) and z[-1]>0
    mix(out,red(0,zero,I),z[-1])
    for v,(k,r,c,x) in zip(z,relations):
        r=checklist(r,4);c=checklist(c,4);extra=read(x,4)
        assert k in (0,1,2) and len(r)==len(c) and len(r) in (3,4)
        if len(r)==3:
            assert k!=2
            terms=identity(r,c)
        else:terms=[(s,(-1,-1,y)) for s,y in det(r,c)]
        for t,(i,j,y) in terms:mix(out,red(k,four,term(i,j,extra+y)),t*v)

def matrix(a,b):
    if not a:return [(1,I)]
    if len(a)==1:return [(1,(a[0],b[0],()))]
    return identity(a,b)
def lower_product(n,lower):
    assert n>0 and len(lower)==n*(n+1)//2 and all(type(v)==int for v in lower)
    L=[lower[i*(i+1)//2:(i+1)*(i+2)//2] for i in range(n)]
    for i in range(n):
        assert L[i][-1]>0
        for j in range(i+1):
            yield i,j,sum(a*b for a,b in zip(L[i],L[j]))*(1+int(i!=j))
def weight(f):
    assert len(f)==3 and all(type(v)==int and v in range(5) for v in f)
    polys=[(2,-1),(0,1),(0,0,1),(4,-4,1),(0,2,-1)]
    p=[polys[v] for v in f]
    return [(e+(0,0,0),p[0][e[0]]*p[1][e[1]]*p[2][e[2]]) for e in product(*(range(len(q)) for q in p))]
def expand(g,L,sub):
    raw={}
    for i,j,v in lower_product(len(g),L):
        a,x=g[i];b,y=g[j]
        for s,(u,w,h) in matrix(a,b):
            add(raw,term(u,w,x+y+h),v*s)
    ans={}
    for (a,b,x),v in raw.items():
        for s,y in det(sub,sub):add(ans,term(a,b,x+y),s*v)
    return ans
def leg(l):
    # Rodrigues' formula
    return [(l-2*i,Q((-1)**i*comb(l,i)*comb(2*l-2*i,l),2**l)) for i in range(l//2+1)]
def odd(k):
    z=1
    while k>0:z*=k;k-=2
    return z
@cache
def addition(l):
    # For a uniform point w on S^2, integrate P_l(w_1) P_l(x w_1+sqrt(1-x^2) w_2).
    poly={}
    for m,a in leg(l):
        for n,b in leg(l):
            for j in range(0,n+1,2):
                k=m+n-j
                assert not k%2
                moment=Q(odd(k-1)*odd(j-1),odd(k+j+1))
                for v in range(j//2+1):
                    add(poly,n-j+2*v,(2*l+1)*a*b*comb(n,j)*moment*(-1)**v*comb(j//2,v))
    assert poly==dict(leg(l))
    return leg(l)
def spin(g,L,l):
    assert type(l)==int and 0<=l<=10
    off={};same={}
    for i,j,v in lower_product(len(g),L):
        a,x=g[i];b,y=g[j]
        for s,(u,w,h) in matrix(a,b):add(same,term(u,w,x+y+h),s*v)
        p=(0,1,3)
        B=tuple(p[t] for t in b);Y=tuple((p[r],p[t]) for r,t in y)
        for s,(u,w,h) in matrix(a,B):
            for power,z in addition(l):
                add(off,term(u,w,x+Y+h+((2,3),)*power),s*v*z)
    return off,same


def collect(vectors,records):
    tables={};parts={};statistics=Counter()
    for tp,mode,n,f,sb,ix,lower in records:
        statistics[tp]+=1
        assert mode in ('T','B','S','R') and n in (3,4)
        if (n,ix) not in tables:
            g=[(checklist(a,n),read(x,n)) for a,x in vectors[ix]]
            assert len({len(a) for a,x in g})==1 and len(g[0][0])<=2
            tables[n,ix]=g
        g=tables[n,ix]
        assert mode!='R' or not g[0][0]
        if tp=='spin':
            assert n==3 and not sb and mode!='T'
            h,y=spin(g,lower,f)
            mix(parts.setdefault((mode,four),{}),h,1)
            mix(parts.setdefault((mode,diag),{}),y,Q(1,3))
        else:
            assert tp in ('local','cap')
            h=expand(g,lower,checklist(sb,n))
            if n==4:
                assert f==[1,1,1,1] and tp=='local'
                mix(parts.setdefault((mode,four),{}),h,1)
            elif tp=='local':
                for e,v in weight(f):mix(parts.setdefault((mode,e),{}),h,v)
            else:
                assert mode=='S'
                for e,t in weight(f):
                    if not t:continue
                    for m,v in h.items():
                        z,H=trace(m)
                        add(parts.setdefault(('S',e),{}),H,2*v*t*z)
                        i,j,x=m
                        for r in range(3):
                            u=list(e);u[r]+=1
                            h1=term(-1,-1,x+(((i,r),(j,r)) if i>=0 else ()))
                            add(parts.setdefault(('S',tuple(u)),{}),h1,-v*t)
    print('positive Gram blocks',len(records),dict(statistics))
    return parts

def charges(out,parts,alpha):
    def emit(k,i,m,z):
        p=list(range(6))+[-1]
        p[i],p[0]=p[0],p[i]
        mix(out,red(k,transport(e,p),apply(m,p)),z)
    for (mode,e),D in parts.items():
        for m,v in D.items():
            n,H=trace(m)
            if mode=='S':emit(0,0,m,v)
            elif mode=='R':
                emit(0,0,m,v)
                emit(0,1,m,-v*alpha/(1-2*alpha))
            elif mode=='B':
                emit(0,0,H,(1-2*alpha)*n*v)
                emit(0,0,m,-v)
                emit(0,1,m,v)
                emit(0,1,H,-alpha*n*v)
            else:
                emit(0,0,m,v)
                emit(0,0,H,-alpha*n*v)
                emit(1,0,m,v)
                emit(1,0,H,Q(-n*v,3))
                for i in range(3):emit(2,i,H,(2 if i==0 else -1)*n*v)
def verify(filename):
    with gzip.open(filename,'rt') as f:unit,v,z,relations,vectors,records=json.load(f)
    assert type(unit)==int and unit>0 and type(v)==str
    v=Q(v)
    assert Q(79313,100000)<=v<1
    t=3+6*v
    assert t>6 and t*(t-6)**2>24
    alpha=(1-v)/3
    out={}
    signed(out,z,relations)
    print('visibility',v,'signed identities',len(relations))
    charges(out,collect(vectors,records),alpha)
    sigma=[Q(0)]*3
    for (k,e,m),c in out.items():sigma[k]+=abs(c)*(2**sum(e))
    cost,U,b=sigma
    # Mean trace of all six costs is 1. Conditional mean over assigned triples
    # of the three trace sums is 3. No trace-ratio penalty is needed.
    err=cost+2*U+Q(2,3)*b
    gap=z[-1]-err
    print('upper coefficient sums in units 1e-12',*[-(-w*10**12//unit) for w in sigma])
    print('target',Q(z[-1],unit),'error',err/unit)
    print('lower margin',gap*10**12//unit,'times 1e-12')
    assert gap>0
    print('PASS',v)
    return v
if __name__=='__main__':
    if len(sys.argv)>1:
        for path in sys.argv[1:]:verify(path)
    else:assert verify('v800.json.gz')==Q(4,5)
