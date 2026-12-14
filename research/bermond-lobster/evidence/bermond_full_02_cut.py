"""Replay for 02_cut. Standard Python 3.10+, assertions required.
Larger tests check compact arithmetic and block identities without
materializing enormous paths. Smaller tests reconstruct physical trees.
"""
from fractions import Fraction
from random import Random
from itertools import product
from array import array
from collections import Counter,defaultdict
from types import SimpleNamespace

def separate(E,uv,demand):
    """Initial offsets and weighted rounding, sections 1-2."""
    old=len(demand);u,v=uv
    cand=list(E);cand.remove(uv)
    active=set(range(old))
    deg=Counter(i for e in E for i in e)
    d=list(demand)
    assert sum(d)>0 or old>=3
    if not sum(d):
        leaf=next(i for i in active if i not in uv and deg[i]==1)
        e=next(e for e in cand if leaf in e)
        cand.remove(e);active.remove(leaf)
        p,=set(e)-{leaf};d[p]=1
    spare=next(i for i,k in enumerate(d) if k)
    d[spare]-=1
    G=defaultdict(list)
    for x,y in cand:G[x].append(y);G[y].append(x)
    unused=set(range(3*old));seen=set();off={}
    todo=[(v,None),(u,None)]
    while todo:
        x,p=todo.pop()
        j=next(j for j in sorted(unused)if p is None or abs(j-off[p])not in seen)
        if p is not None:seen.add(abs(j-off[p]))
        off[x]=j
        unused.remove(j)
        todo.extend((y,x)for y in G[x] if y!=p)
    assert len(seen)==len(cand) and set(off)==active
    off={i:x*8 for i,x in off.items()}
    D=sum(d)
    blocks=[[],[]]
    if not D:
        c=max(off.values())+3
    else:
        def mean():return Fraction(sum(x*d[i] for i,x in off.items()),D)
        mu=mean()
        nearest=min(off.values(),key=lambda x:abs(mu-x))
        if nearest>mu:
            top=max(off.values());off={i:top-x for i,x in off.items()}
            mu=mean();nearest=top-nearest
        if 1<=mu-nearest<2:
            off={i:2*x for i,x in off.items()};mu=mean()
        c=int(mu)
        lo=[];hi=[]
        for i,x in off.items():
            if not d[i]:continue
            if x<mu:lo.append([i,(mu-x)*d[i]])
            elif x>mu:hi.append([i,(x-mu)*d[i]])
            else:
                blocks[0].append((i,i,d[i]));d[i]=0
        while lo and hi:
            i,l=lo[-1];j,h=hi[-1]
            x,y=off[i],off[j];a=min(l,h)
            frac=a/((mu-x)*(y-mu))
            for h0,rate in enumerate([c+1-mu,mu-c]):
                q=int(frac*rate);r=c+h0
                if q:
                    assert x<=r<=y
                    blocks[h0].append((i,j,q))
                    d[i]-=q*(y-r);d[j]-=q*(r-x)
            if l==a:lo.pop()
            else:lo[-1][1]-=a
            if h==a:hi.pop()
            else:hi[-1][1]-=a
        assert not lo and not hi
    assert c-1 not in off.values() and c+1 not in off.values()
    assert min(d)>=0 and sum(d)<=96*old*old
    # Verify actual displacements on one copy of each block.
    lengths=[0,0];paid=Counter()
    for h,grp in enumerate(blocks):
        b=c+h
        for i,j,q in grp:
            P=[i] if i==j else [i]*(off[j]-b)+[j]*(b-off[i])
            assert sorted(k+b-off[x]for k,x in enumerate(P))==list(range(len(P)))
            lengths[h]+=len(P)*q
            for x in P:paid[x]+=q
    assert sum(lengths)+sum(d)+1==sum(demand)+(old>len(active))
    for i in active:assert d[i]+paid[i]+(i==spare)==demand[i]+(old>len(active) and i==spare)
    return cand,off,c,d,spare,blocks,lengths,active

def fixed(E,uv,demand):
    H,off,c,d,spare,blk,D,old=separate(E,uv,demand)
    u,v=uv;X,W,Z=-1,-2,-3
    off[X]=c-1;off[W]=c+1
    free=set(off.values())
    dif={abs(off[i]-off[j])for i,j in H}
    def allowed(x,y):return x not in free and abs(x-off[y])>=3 and abs(x-off[y]) not in dif
    def attach(i,j,k):
        assert allowed(k,j)
        H.append((i,j));off[i]=k;dif.add(abs(k-off[j]));free.add(k)
    z=next(i for i in range(200*len(d)) if allowed(i,u) and allowed(i,X) and abs(i-off[u])!=abs(i-off[X]))
    attach(Z,u,z);H.append((Z,X));dif.add(abs(z-off[X]))
    k=-4
    for j,b in enumerate(d):
        for _ in range(b):
            a=next(i for i in range(200*(len(d)+len(H)))if allowed(i,j))
            attach(k,j,a);k-=1
    a=next(i for i in range(200*(len(d)+len(H)))if allowed(i,spare) and allowed(i+1,spare))
    attach(k,spare,a)
    assert len(H)==len(off)-3 and len(dif)==len(H)
    return H,off,c,k,blk,D,old

def prepare(E,uv,demand,residue,small=False):
    H,off,c,key,blk,D,old=fixed(E,uv,demand)
    u,v=uv;eps=residue%2
    k=len(off)-1;M=max(abs(off[key]+1),max(map(abs,off.values())))
    Z=2*M+3;rho=10*(k+M+1)
    if small:
        Z=1+max(abs(off[i]+s*(i==key)-off[j]-s*(j==key))for i,j in H for s in (0,1))//2
        rho=Z+1-min(off.values())
    delta=k+1-eps
    theta=(k+1+eps+delta**2)//2
    options=[]
    for j in (0,1):
        r={i:rho+x+j*(i==key)for i,x in off.items()}
        dif={abs(r[i]-r[l])for i,l in H}
        assert len(dif)==len(H) and min(dif)>=3 and max(dif)<=2*Z
        assert len(set(r.values()))==len(r) and min(r.values())>Z
        dy=theta-2*sum(r.values())+r[v]+sum(w-1 for w in dif)
        assert dy<0
        options.append((r,dif,dy))
    t=20*(k+1)*(rho+M+1)
    if small:t=1+max(max(r.values())-dy for r,_,dy in options)
    a=k+1+t;b=t+eps;n=a+b
    C=b+rho+c
    result=[]
    for r,dif,dy in options:
        ry=t+dy
        assert max(r.values())<ry<t and (small or ry>t//2)
        tail=n-k-1
        assert tail==2*t+eps
        W=a*(a-1)+b*(b-1)-2*sum(r.values())+r[v]-ry
        assert W==(n-2)*(n-1)//2-1-sum(f-1 for f in dif)
        assert n-3==tail+len(H)
        y=b-1-ry if eps else b+ry
        w=b+r[-2]
        assert w==C+1 and b+r[-1]==C-1
        m=2*C*(n-1)+w+y;B=m-1-C;J=m+n-1
        assert B>0 and J==B+n+C and J<=2*m
        assert (m-1)*(m-2)+2*C*n+2*B+w+y==m*m
        g=6+2*m+tail
        if g%4==residue:
            result.append(SimpleNamespace(**{s:h for s,h in locals().items()
                if s in 'r dif ry y w m B J g a b n C k D eps t tail H Z old off blk c key u v'.split()}))
    assert len(result)==1
    P=result[0]
    assert P.g+4*P.J<=10**22*len(demand)**8
    return P

def connect(A,i,j):
    x,y=A[i],A[j]
    assert x>=0 and y>=0 and x!=j
    A[i]=A[j]=-1
    A[x],A[y]=y,x
    return x,y

def finish(A,D,s):
    """Cross-sum path completion, using one-step lookahead (02_completion)."""
    def moves(t):
        for i in range(min(top,t-1),max(-1,D+t-len(A)-1),-1):
            j=D+t-1-i
            if A[i]>=0 and A[j]>=0 and (A[i]!=j or t==1):
                yield i,j
    top=D-1
    while s:
        while A[top]<0: top-=1
        for i,j in moves(s):
            if s==1:break
            x,y=connect(A,i,j)
            if next(moves(s-1),None) is not None:break
            A[i],A[x],A[j],A[y]=x,i,y,j
        else:raise ArithmeticError(s)
        yield i,j-D
        s-=1

def realize(P):
    """All edge endpoint labels of the actual seed with all demands restored."""
    a,b,B,n,C,J,m=P.a,P.b,P.B,P.n,P.C,P.J,P.m
    d,e=P.D
    for i,j in P.H:
        yield B+b+P.r[i],B+b+P.r[j]
    A=array('i',range(n))
    for i in P.r:A[a-1-P.r[i]]=-1
    v=a-1-P.r[P.v]
    y=a-1-P.ry if not P.eps else n-1-P.ry
    assert A[y]==y
    A[v],A[y]=y,v
    for s in range(2,2*P.Z):
        if s+1 in P.dif:continue
        i=(s+1)//2;j=s//2
        connect(A,a-1-i,n-1-j)
        yield B+b+i,B+b-1-j
    for i,j in finish(A,a,n-1-2*P.Z):
        yield B+n-1-i,B+j
    W,Y=B+P.w,B+P.y
    bridge=[B+C-1,J+d,J+2+d,J+1+d,W]
    yield from zip(bridge,bridge[1:])
    A=array('i',range(3*m))
    A[B:B+n]=array('i',[-1])*n
    A[J:2*m]=array('i',[-1])*(2*m-J)
    A[W],A[Y]=Y,W
    for i,j in finish(A,2*m,2*m):
        yield i,J+m+2+d+e-j
    for h,grp in enumerate(P.blk):
        start=cursor=J+h*(3+d)
        for i,j,q in grp:
            ar=[i] if i==j else [i]*(P.off[j]-P.c-h)+[j]*(P.c+h-P.off[i])
            for _ in range(q):
                for o in ar:
                    yield B+b+P.r[o],cursor
                    cursor+=1
        assert cursor-start==P.D[h]

def extend(P,t):
    """Optional +4t insertion on uz."""
    if not t:
        yield from realize(P)
        return
    N=P.J+P.m+2+sum(P.D)
    p=P.B+P.b+P.r[P.u]
    q=P.B+P.b+P.r[-3]
    assert max(p,q)<=t
    seen=False
    for i,j in realize(P):
        if i==q and j==p:seen=True
        else:yield N+2*t+1-i,N+2*t+1-j
    assert seen
    D=2*t+1
    A=array('i',range(D+2*t-1))
    A.extend(array('i',[-1])*(1+max(p,q)))
    for i,j in [(t+p,t+q),(4*t+p,4*t+q)]:
        A[i],A[j]=j,i
    yield t+p,t+q
    for i,j in finish(A,D,4*t):yield i,N+4*t-j

def check(E,uv,demand,P,t=0):
    N=P.J+P.m+2+sum(P.D)
    M=N+4*t
    lift=lambda i:N+2*t+1-i if t else i
    owners={lift(P.B+P.b+P.r[i]):i for i in P.old}
    keep={tuple(sorted(e)) for e in E if e!=uv and set(e)<=P.old}
    leaves=Counter({i:demand[i] for i in P.old})
    for i,j in E:
        if i not in P.old: leaves[j]+=1
        elif j not in P.old: leaves[i]+=1
    d=Counter({i:demand[i] for i in P.old})
    for i,j in E:
        if i in P.old:d[i]+=1
        if j in P.old:d[j]+=1
    assert M==len(E)-1+P.g+4*t+sum(demand)
    roots=array('i',range(M+1))
    def find(i):
        while roots[i]!=i:
            roots[i]=roots[roots[i]];i=roots[i]
        return i
    degrees=array('i',[0])*(M+1)
    adjacent=defaultdict(list)
    mask=bytearray(M+1)
    for i,j in extend(P,t):
        assert 0<=i<=M and 0<=j<=M
        w=abs(i-j)
        assert w and not mask[w]
        mask[w]=1
        degrees[i]+=1;degrees[j]+=1
        a,b=find(i),find(j)
        assert a!=b
        roots[a]=b
        for x,y in [(i,j),(j,i)]:
            if x in owners:adjacent[owners[x]].append(y)
        if i in owners and j in owners:
            keep.remove(tuple(sorted((owners[i],owners[j]))))
    assert not keep and sum(mask)==M
    for i in range(M+1):
        if i in owners:
            o=owners[i]
            assert degrees[i]==d[o]
            assert sum(y not in owners and degrees[y]==1 for y in adjacent[o])==leaves[o]
        else:assert degrees[i] in (1,2)
    assert degrees.count(1)==sum(leaves.values())+sum(v==1 for v in d.values())
    return M

def run():
    rnd=Random(87034)
    stats=Counter()
    for d in range(2,17):
        for _ in range(20):
            E=[(i,rnd.randrange(i))for i in range(1,d)]
            uv=rnd.choice(E)
            demand=[rnd.choice([0,1,2,5,100,rnd.randrange(10**35)])for _ in range(d)]
            if not sum(demand) and d==2:demand[0]=1
            for r in range(4):
                P=prepare(E,uv,demand,r)
                assert P.g%4==r
                stats['compact']+=1
                stats['two cuts']+=int(min(P.D)>0)
    print(stats)
    total=0
    for d,L,r,grow in [(2,[1,15],0,True),(2,[1,100],1,False),
                         (2,[30,40],2,False),(3,[0,0,0],3,False)]:
        E=[(j,j+1)for j in range(d-1)]
        P=prepare(E,E[0],L,r,True)
        M=check(E,E[0],L,P,P.J if grow else 0)
        print('physical',d,L,r,P.D,grow,M)
        total+=M
    print('total physical edges',total)
if __name__=='__main__':run()
