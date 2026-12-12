"""Exact checker for marked six-slot moment certificates. Python standard library only."""
import gzip,json,sys
from itertools import permutations,combinations,product
from functools import lru_cache
from fractions import Fraction as Q
cache=lru_cache(None)
assert __debug__
alpha=Q(20687,300000)
ratio=1/alpha-2
nodes=tuple(range(6))
empty=(0,)*6
identity=(-1,-1,())
four=(1,1,1,1,0,0)
def add(d,k,z):
    if not z:return
    q=d.get(k,0)+z
    if q:d[k]=q
    else:d.pop(k,None)
def join(d,h,z):
    for k,c in h.items():add(d,k,z*c)
def word(a,b,x):
    return a,b,tuple(sorted(p for p in x if p[0]!=p[1]))
def rev(x):return tuple((j,i) for i,j in x)
def adj(m):
    a,b,x=m
    return word(b,a,rev(x))
def tr(m):
    a,b,x=m
    if a<0:return 3,m
    return 1,word(-1,-1,x+((b,a),))
def swap(m,p):
    a,b,x=m
    return word(p[a] if a>=0 else a,p[b] if b>=0 else b,((p[i],p[j]) for i,j in x))
def mv(e,p):
    s=[0]*6
    for i in nodes:s[p[i]]+=e[i]
    return tuple(s)
def degree(m):
    a,b,x=m
    c=[0]*6
    if b>=0:c[b]+=1
    for i,j in x:c[i]+=1
    return c
def neutral(m):
    return degree(m)==degree(adj(m))
def read_edges(seq,n):
    assert all(type(u)==int and 0<=u and u//4<n and u%4<n and u//4!=u%4 for u in seq)
    return tuple(divmod(u,4) for u in seq)
@cache
def determinant(rows,cols):
    assert len(set(rows))==len(rows)==len(cols)==len(set(cols))
    ans=[]
    for p in permutations(range(len(rows))):
        inv=sum(p[i]>p[j] for i,j in combinations(range(len(rows)),2))
        ans.append(((-1)**inv,tuple((a,cols[j]) for a,j in zip(rows,p) if a!=cols[j])))
    return ans
@cache
def difference(rows,cols):
    # det(G_rc) I - V_c adj(G_rc) V_r^*. Zero when len(rows)=3.
    result=[(s,(-1,-1,x)) for s,x in determinant(rows,cols)]
    for i,a in enumerate(rows):
        for j,b in enumerate(cols):
            r=rows[:i]+rows[i+1:];c=cols[:j]+cols[j+1:]
            for s,x in determinant(r,c):result.append((-s*(-1)**(i+j),(b,a,x)))
    return result
@cache
def triangle(m):
    a,b,x=m
    if a!=-1 or len(x)<3:return None
    h=tuple(sorted({i for i,j in x}))
    if len(h)!=3:return None
    i,j,k=h
    if x.count((i,j))==x.count((j,i)):return None
    if x.count((i,j))<x.count((j,i)):x=rev(x)
    cyc=((i,j),(j,k),(k,i))
    z=list(x)
    for t in cyc:z.remove(t)
    z=tuple(sorted(z))
    D={};base=word(-1,-1,x)
    for s,(a,b,y) in difference(h,h):
        M=word(a,b,z+y)
        add(D,min(M,adj(M)),s)
    divisor=D.pop(min(base,adj(base)))
    assert divisor in (1,2)
    return [(g,Q(-c,divisor)) for g,c in D.items() if c]
@cache
def maps(k,t,used):
    l=1 if k==0 else 3
    if k==0:front=[(0,)]
    elif k==1:front=list(permutations(range(3)))
    else:front=[(0,1,2),(0,2,1)]
    start=l+(t>=l)
    out=[]
    for f in front:
        for tail in permutations(range(start,start+len(used))):
            p=list(nodes)
            p[:l]=f
            if t>=l:p[t]=l
            for i,j in zip(used,tail):p[i]=j
            out.append(tuple(p))
    return out
@cache
def reduce(k,t,e,m):
    a,b,x=m
    if k==0 and 0 in (a,b):return {}
    if K==A and e[t]:
        h=list(e);h[t]=0
        return {key:v*(A**e[t]) for key,v in reduce(k,t,tuple(h),m).items()}
    assert neutral(m)
    l=1 if k==0 else 3
    c=degree(m)
    used=tuple(i for i in range(l,6) if i!=t and (c[i] or e[i]))
    for z in used:
        if e[z]!=1 or c[z]>1:continue
        pinned=set(range(l))|set(used)|{t}
        pinned.remove(z)
        free=6-len(pinned)
        if c[z]==0:
            H=m;overall=6
        else:
            overall=2
            # Reconnect the path at z, with its one projector replaced by I.
            if a==b==z:H=(-1,-1,x)
            else:
                pairs=tuple(p for p in x if z not in p)
                before=next((i for i,j in x if j==z),None)
                after=next((j for i,j in x if i==z),None)
                if z==a:H=word(after,b,pairs)
                elif z==b:H=word(a,before,pairs)
                else:H=word(a,b,pairs+((before,after),))
        q=list(e);q[z]=0
        out={}
        join(out,reduce(k,t,tuple(q),H),Q(overall,free))
        for i in pinned:
            p=list(nodes);p[z]=i
            join(out,reduce(k,t,mv(e,p),swap(m,p)),Q(-1,free))
        return out
    rel=triangle(m) if k!=2 else None
    if rel:
        out={}
        for g,v in rel:join(out,reduce(k,t,e,g),v)
        return out
    return {min((k,p[t],mv(e,p),swap(g,p)) for p in maps(k,t,used) for g in [m,adj(m)]):1}


def pd(n,entries):
    assert n>=1 and len(entries)==n*(n+1)//2 and all(type(z)==int for z in entries)
    mat=[[entries[max(i,j)*(max(i,j)+1)//2+min(i,j)] for j in range(n)] for i in range(n)]
    den=1
    for i in range(n):
        diag=mat[i][i]
        assert diag>0
        for j in range(i+1,n):
            for k in range(i+1,j+1):
                v,r=divmod(mat[j][k]*diag-mat[j][i]*mat[k][i],den)
                assert not r
                mat[j][k]=v
        den=diag
def possible(t):
    # All products of up to two endpoint distances per local slot.
    bounds=[(K,A) if i==t else (L,B) for i in range(3)]
    def univariate(lo,hi):
        return [[1],[-lo,1],[hi,-1],[lo**2,-2*lo,1],[-hi*lo,lo+hi,-1],[hi**2,-2*hi,1]]
    out=set()
    for a,b,c in product(*(univariate(l,h) for l,h in bounds)):
        poly=[]
        for i,j,k in product(range(len(a)),range(len(b)),range(len(c))):
            s=a[i]*b[j]*c[k]
            if s:poly.append(((i,j,k,0,0,0),s))
        out.add(tuple(poly))
    return out
def zeros(total,z,relations):
    assert len(relations)+1==len(z) and all(type(v)==int for v in z) and z[-1]>0
    for coeff,(k,t,r,c,x) in zip(z,relations):
        assert k in (0,1,2) and t in nodes and set(r+c)<=set(range(4)) and len(r) in (3,4)
        ex=read_edges(x,4);r=tuple(r);c=tuple(c)
        if len(r)==4:base=[(v,(-1,-1,y)) for v,y in determinant(r,c)]
        else:base=difference(r,c)
        for v,(i,j,y) in base:
            G=word(i,j,ex+y)
            assert neutral(G) and (k!=2 or i<0)
            join(total,reduce(k,t,four,G),coeff*v)
    join(total,reduce(0,0,empty,identity),z[-1])

@cache
def outer(a,b):
    if len(a)==0:return [(1,identity)]
    if len(a)==1:return [(1,(a[0],b[0],()))]
    return difference(a,b)
def expansion(rows,lower,sub):
    n=len(rows)
    pd(n,lower)
    partial={}
    for i,(a,x) in enumerate(rows):
        for j,(b,y) in enumerate(rows[:i+1]):
            q=lower[i*(i+1)//2+j]*(1+int(i!=j))
            if not q:continue
            for z,(u,v,g) in outer(a,b):
                M=word(u,v,x+rev(y)+g)
                add(partial,min(M,adj(M)),q*z)
    out={}
    for (u,v,g),c in partial.items():
        for z,h in determinant(sub,sub):
            M=word(u,v,g+h)
            add(out,min(M,adj(M)),c*z)
    return out
def positive(total,vectors,polys,blocks):
    weights=[None]
    assert polys[0] is None
    for pairs in polys[1:]:
        assert all(type(z)==str and len(e)==3 and all(type(i)==int for i in e) for e,z in pairs)
        weights.append(tuple((tuple(e)+(0,0,0),Q(z)) for e,z in pairs))
    good={t:possible(t) for t in (2,5)}
    table={};by={}
    for u,(mode,i,j,t,f,sb,idx,lower) in enumerate(blocks):
        assert mode in ('T','B','S','R') and i in range(3) and j in range(3) and i!=j
        n=4 if f==0 else 3
        assert t in (*range(n),5) and set(sb)<=set(range(n))
        if f!=0:
            assert t in (2,5) and weights[f] in good[t]
        if (idx,n) not in table:
            g=[]
            for a,x in vectors[idx]:
                assert len(a)<=2 and len(a)==len(set(a)) and set(a)<=set(range(n))
                g.append((tuple(a),read_edges(x,n)))
            assert len({len(a) for a,x in g})==1
            table[idx,n]=g
        g=table[idx,n]
        assert mode!='R' or not g[0][0]
        M=expansion(g,lower,tuple(sb))
        key=(mode,i,j,t,f)
        join(by.setdefault(key,{}),M,1)
    accumulated={}
    for (mode,i,j,t,f),D in by.items():
        for e,q in (weights[f] if f else [(four,1)]):
            join(accumulated.setdefault((mode,i,j,t,e),{}),D,q)
    def emit(k,u,G,z):
        p=list(nodes)
        p[u],p[0]=p[0],p[u]
        join(total,reduce(k,p[t],mv(e,p),swap(G,p)),z)
    for (mode,i,j,t,e),D in accumulated.items():
        for M,z in D.items():
            assert neutral(M)
            h,H=tr(M)
            if mode=='S':emit(0,i,M,z)
            elif mode=='R':
                emit(0,i,M,z)
                emit(0,j,M,-z/ratio)
            elif mode=='B':
                emit(0,j,M,z)
                emit(0,i,M,-z)
                emit(0,i,H,z*h*(1-2*alpha))
                emit(0,j,H,-z*h*alpha)
            else:
                emit(0,i,M,z)
                emit(0,i,H,-z*h*alpha)
                emit(1,0,M,z)
                emit(1,0,H,Q(-z*h,3))
                for k in range(3):emit(2,k,H,z*h*(2 if k==i else -1))

def centered(total):
    from math import comb
    out={}
    for (channel,t,e,m),c in total.items():
        P={empty:c}
        for i,k in enumerate(e):
            if k==0:continue
            u,v=(K,A) if i==t else (L,B)
            mon=[comb(k,j)*((v-u)/2)**j*((v+u)/2)**(k-j) for j in range(k+1)]
            P={f[:i]+(j,)+f[i+1:]:a*b for f,a in P.items() for j,b in enumerate(mon) if b}
        for f,v in P.items():
            l=1 if channel==0 else 3
            d=degree(m)
            used=tuple(i for i in range(l,6) if i!=t and (d[i] or f[i]))
            h=min((channel,p[t],mv(f,p),swap(g,p)) for p in maps(channel,t,used) for g in (m,adj(m)))
            add(out,h,v)
    sigma=[Q(0)]*3
    for (k,t,e,m),z in out.items():sigma[k]+=abs(z)
    return sigma
def verify(filename):
    global A,K,B,L
    with gzip.open(filename,'rt') as f:unit,k,a,l,b,z,code,V,P,blocks=json.load(f)
    assert type(unit)==int and unit>0 and all(type(t)==str for t in (k,a,l,b))
    K,A,L,B=map(Q,(k,a,l,b))
    assert 0<=K<=A<=2 and 0<=L<=B<=2
    reduce.cache_clear()
    total={}
    zeros(total,z,code)
    positive(total,V,P,blocks)
    sigma=[Q(0)]*3
    for (channel,t,e,m),c in total.items():
        sigma[channel]+=abs(c)*(A**e[t])*(B**(sum(e)-e[t]))
    print('raw upper sums in units 1e-12',*[-(-v*10**12//unit) for v in sigma])
    sigma=list(map(min,sigma,centered(total)))
    cost,op,scalar=sigma
    err=ratio*(cost+2*op+Q(2,3)*scalar)
    gap=z[-1]-err
    print('physical mark',K/2,A/2,'others',L/2,B/2)
    print('PD blocks',len(blocks),'signed relations',len(code))
    print('upper coefficient sums in units 1e-12',*[-(-v*10**12//unit) for v in sigma])
    print('target',Q(z[-1],unit),'error',err/unit,'lower margin',gap*10**12//unit,'times 1e-12')
    assert gap>0
    print('PASS 79313/100000')
    return K/2,A/2,L/2,B/2
if __name__=='__main__':
    if len(sys.argv)>1:
        for x in sys.argv[1:]:verify(x)
    else:
        for name,limits in [('band',('0.68','0.72','0.40','0.52')),('high',('0.70','0.78','0.40','0.50'))]:
            assert verify(name+'.json.gz')==tuple(map(Q,limits))
        print('PASS both intervals')
