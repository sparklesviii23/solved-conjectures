"""Conditional contractions for projections with real representatives. Doubled weights."""
from words import *
from itertools import combinations as choose,combinations_with_replacement as choices,product
from collections import defaultdict, Counter
import sdp,solver,sys
env=os.getenv
assert N==6
Z=(0,)*6
W4=(1,1,1,1,0,0)
al=(1-Q(env("VIS",".79313")))/3
def word(a,b,x):
    return min(a,b),max(a,b),tuple(sorted((min(j,k),max(j,k)) for j,k in x if j!=k))
def perm(m,p):
    a,b,x=m
    return word(p[a],p[b],((p[i],p[j]) for i,j in x))
def move(e,p):
    q=[0]*N
    for i,c in enumerate(e):q[p[i]]+=c
    return tuple(q)
def count(m):
    a,b,x=m
    c=[0]*N
    if a>=0:c[a]+=1;c[b]+=1
    for j,k in x:c[j]+=1;c[k]+=1
    return c
@memo(None)
def determinant(r,c):
    out=[]
    for p in itertools.permutations(range(len(r))):
        x=tuple((a,c[j]) for a,j in zip(r,p) if a!=c[j])
        out.append(((-1)**sum(p[i]>p[j] for i,j in choose(range(len(p)),2)),x))
    return out
@memo(None)
def delta(r,c):
    out=[]
    for z,x in determinant(r,c):out.append((z,(-1,-1,x)))
    for i,a in enumerate(r):
        for j,b in enumerate(c):
            for z,x in determinant(r[:i]+r[i+1:],c[:j]+c[j+1:]):
                out.append((z*(-1)**(1+i+j),(b,a,x)))
    return out
@memo(None)
def triangle(m):
    a,b,x=m
    if a!=-1 or len(x)<3:return None
    h=tuple(sorted({i for e in x for i in e}))
    if len(h)!=3:return None
    y=list(x)
    for t in choose(h,2):
        if t not in y:return None
        y.remove(t)
    out={}
    for s,(i,j,z) in delta(h,h):push(out,{word(i,j,tuple(y)+z):s},1)
    assert out.pop(m)==2
    return out
@memo(None)
def red(k,e,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    c=count(m)
    assert all(t%2==0 for t in c)
    l=support[k]
    used=tuple(i for i in range(l,N) if e[i] or c[i])
    z=next((i for i in used if e[i]==1 and c[i]<=2),None)
    if z is None:
        if k!=2:
            relation=triangle(m)
            if relation:
                out={}
                for n,h in relation.items():push(out,red(k,e,n),Q(-h,2))
                return out
        return {(k,*min((move(e,p),*perm(m,p)) for p in orbits(k,used))):Q(1)}
    ans={}
    other=tuple(i for i in range(l))+tuple(i for i in used if i!=z)
    free=N-len(other)
    if c[z]==0:term=m;mult=6
    elif a==b==z:term=word(-1,-1,x);mult=2
    else:
        neighbors=[j if i==z else i for i,j in x if i==z or j==z]
        y=[q for q in x if z not in q]
        if a==z:term=word(neighbors[0],b,y)
        elif b==z:term=word(a,neighbors[0],y)
        else:term=word(a,b,y+[tuple(neighbors)])
        mult=2
    q=list(e);q[z]=0;q=tuple(q)
    push(ans,red(k,q,term),Q(mult,free))
    for j in other:
        p=list(range(N))+[-1];p[z]=j
        push(ans,red(k,move(e,p),perm(m,p)),Q(-1,free))
    return ans
@memo(None)
def op(mode,m,e):
    d={}
    a,b,x=m
    if a<0:s,H=3,m
    else:s,H=1,word(-1,-1,x+((a,b),))
    def add(k,g,mark,c):
        if mark==0:push(d,red(k,e,g),c)
        else:
            p=list(range(N))+[-1];p[0],p[mark]=mark,0
            push(d,red(k,move(e,p),perm(g,p)),c)
    if mode=='S':add(0,m,0,1)
    if mode=='R':
        assert m[0]==-1
        add(0,m,0,1);add(0,m,1,-al/(1-2*al))
    if mode=='B':
        add(0,m,1,1);add(0,m,0,-1)
        add(0,H,0,(1-2*al)*s);add(0,H,1,-al*s)
    if mode=='T':
        add(0,m,0,1);add(0,H,0,-al*s)
        add(1,m,0,1);add(1,H,0,Q(-s,3))
        for r in range(3):add(2,H,r,s*(2 if r==0 else -1))
    return d

@memo(None)
def mask(r):
    return sum(1<<i for i in r)
@memo(None)
def powers(n,h):
    E=list(choose(range(n),2))
    ans=[]
    for l in range(h+1):
        for x in choices(E,l):
            c=0
            for q in x:c^=mask(q)
            ans.append((x,c))
    return ans
def signed(q):
    seen=set()
    for r,s in product(choose(range(4),3),repeat=2):
        if r>s:continue
        for x,ch in powers(4,2*q-2):
            if ch!=(mask(r)^mask(s)):continue
            yield from rankcols(r,s,x,seen)
    for x,ch in powers(4,2*q-3):
        if not ch:yield from rankcols(tuple(range(4)),tuple(range(4)),x,seen)
def rankcols(r,s,x,seen):
    if len(r)==3:M=delta(r,s)
    else:M=[(v,(-1,-1,k)) for v,k in determinant(r,s)]
    for k in range(len(r)-1):
        C={}
        for c,(i,j,y) in M:push(C,red(k,W4,word(i,j,x+y)),c)
        if not C:continue
        n=tuple(sorted(C.items()));u=tuple((h,-v) for h,v in n)
        if n in seen or u in seen:continue
        seen.add(n)
        yield ('zero',k,r,s,x),0,[C]
def multipliers(n,mode):
    if n==4:yield W4,{W4:1};return
    level=env('LEVEL','1')
    if level in ('0','u'):
        for t in product((0,1),repeat=3):
            if mode in 'TS' and t[1]>t[2]:continue
            if level=='u' and min(t)==0:continue
            e=t+(0,0,0);yield e,{e:1}
    else:
        for i,j,k in product(range(2+int(level=='2')),repeat=3):
            if level=='2' and (i==2)+(j==2)+(k==2)>1:continue
            t=(i,j,k)
            if mode in 'TS' and j>k:continue
            h={Z:1}
            for p,b in enumerate(t):
                out={}
                for key,z in h.items():
                    if b==0:push(out,{key:2*z},1)
                    e=list(key);e[p]+=max(1,b)
                    push(out,{tuple(e):z},-1 if b==0 else 1)
                h=out
            yield t,h
def families(n,d):
    for mode in env('QMODES' if n==4 else 'MODES','TBSR'):
        d0=min(d,int(env('DB',d))) if mode in 'BR' else d
        perms=[(1,2)] if mode=='T' else ([(1,2)] if mode=='S' else ([(2,3)] if n==4 else []))
        for f in (0,2,3):
            if f and not int(env('MINORS',1)):continue
            for sb in choose(range(n),f):
                for typ in ((0,) if mode=='R' else (0,1,2)):
                    h=d0-int(typ==2)-(f+1)//2
                    if h<0:continue
                    groups=defaultdict(list)
                    for x,m in powers(n,h):
                        for a in choose(range(n),typ):
                            if mode=='S' and a==(0,):continue
                            groups[m^mask(a)].append((a,x))
                    for key,g in groups.items():
                        if len(g)<int(env("MIN",1)):continue
                        if n==4 and any(i in sb and j not in sb for i,j in perms):continue
                        if n==4 and any((i in sb)==(j in sb) and key&(1<<i) and not key&(1<<j) for i,j in perms):continue
                        yield mode,sb,g
@memo(None)
def matrix(a,b):
    if len(a)==0:return [(1,I)]
    if len(a)==1:return [(1,(a[0],b[0],()))]
    return delta(a,b)
def gram(n,d):
    if d==0:return
    for mode,sb,g in families(n,d):
        facs=list(multipliers(n,mode))
        cols=[[] for _ in facs]
        for a,(r,x) in enumerate(g):
            for b,(c,y) in enumerate(g[:a+1]):
                C={}
                for s,(i,j,h) in matrix(r,c):
                    for z,t in determinant(sb,sb):
                        push(C,{word(i,j,x+y+h+t):s*z},1+int(a!=b))
                for R,(_,w) in zip(cols,facs):
                    out={}
                    for M,v in C.items():
                        for e,l in w.items():push(out,op(mode,M,e),v*l)
                    R.append(out)
        for (f,w),y in zip(facs,cols):yield (mode,sb,f),len(g),y
def blocks(q,d):
    if q:yield from signed(q)
    yield ('target',),0,[red(0,Z,I)]
    if q:yield from gram(4,q)
    if d:yield from gram(3,d)
def run(q,d):
    if env('COUNT'):
        for n,v in [(3,d),(4,q)]:
            k=[len(g) for mode,sb,g in families(n,v) for f,h in multipliers(n,mode)]
            print(n,len(k),max(k),sum(x*(x+1)//2 for x in k))
        return
    p=sdp.wt.info(blocks(q,d))
    solver.solve([p],int(env("IT",50)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(*map(int,sys.argv[1:]))
