"""Compressed replay for the geometry in 02_dark.md (Python 3.10+, assertions on).
Small-constant stress profiles, not the enormous universal sufficient constants.
The middle matching is checked at the 04_mortar word/scalar interface.
"""
from bisect import bisect_right
from collections import Counter
from random import Random

def sample(seed,thin=False,odd=True):
    rng=Random(seed)
    m=64; a=7; M=8*m; r0=44; bands=(9,24); guard=32
    Dlt=110000+seed*127
    D=8192*Dlt+13; T=D-25*Dlt; L=m*D
    # Old tree is either a path or star; k=0..6 in Walecki or natural order.
    path=[0,6,1,5,2,4,3]
    edges=list(zip(path,path[1:])) if seed&1 else [(0,i) for i in range(1,a)]
    own={m*i:rng.randrange(6) for i in range(a)}
    lens={m*abs(i-j) for i,j in edges}; assert len(lens)==a-1 and 0 not in lens
    sigma=int(odd); pending=a-1
    W=[1]
    while W[-1]<a:W.append(W[-1]*2)
    DS={r:Dlt+2*r-17 for r in bands}
    U0=3*Dlt
    dark=lambda x: x%m in bands and U0<=x//m<U0+DS[x%m]-a
    permanent=lambda r: any((r-g+4)%m<=8 for g in (0,r0,guard))
    H={}; gaps=[]; ownerwidth=Counter()
    # Each tuple in a lane is [time start, time end, k, width].
    def piece(t,u,ks,wide):
        if t>=u:return []
        w=[]; b=t
        for j,k in enumerate(ks,1):
            z=t+(u-t)*j//len(ks)
            width=(2 if not odd else rng.choice((2,2,3,4))) if wide else 1
            if b<z:w.append((b,z,k,width))
            b=z
        return w
    def put(c,r,t,u,whereto):
        # Exclude the whole dark intersection from enumeration when possible.
        now=t
        if c==0 and r in bands:
            e=U0+DS[r]-a
            if now<e and u>U0:
                assert now<=U0 and u>=e
                for j in range(now,U0):whereto.add((0,m*j+r))
                now=e
        for i in range(now,u):
            x=m*i+r
            if c:x=L-1-x
            whereto.add((c,x))
    blank=set(); miss=set(); nhead=0
    for c in (0,1):
      for r in range(m):
        runs=[]
        if (c,r)==(0,0):
            for w in W[:-1]:
                runs+=piece(M*w,(M+4*m+1)*w,range(min(a-1,w),-1,-1),True)
            t=M*W[-1]
        else:
            t=0; k=0
            for w in W:
                z=(M+4*r)*w
                runs+=piece(t,z,range(k,-1,-1),True)
                t=z+w; k=min(a-1,w)
        P=20*Dlt+(1 if c else -1)*4*a*r
        if not c and r in bands:
            runs+=piece(t,U0,range(a-1,-1,-1),True)
            t=U0+DS[r]
        runs+=piece(t,P,[0] if c==0 and r%3==0 else range(a-1,-1,-1),True)
        special=(c,r)==(0,r0)
        rich=permanent(m-1-r if c else r) and not special
        runs+=piece(P+a,T-a*special,range(a-1,-1 if special else 2,-1),rich or not odd or rng.randrange(3)==0)
        if thin:
            runs+=piece(T,D-Dlt//2,[3],True)+piece(D-Dlt//2,D,[2,1,0],True)
        else:runs+=piece(T,D,[3,2,1,0],True)
        prev=score=0
        for b,e,k,w in runs:
            assert prev<=b<e<=D and score<=b-k<e-k<=D
            put(c,r,prev,b,blank);put(c,r,score,b-k,miss)
            prev=e;score=e-k
            nhead+=e-b;ownerwidth[k,w]+=e-b
        put(c,r,prev,D,blank);put(c,r,score,D,miss)
        H[c,r]=([u[0] for u in runs],runs)
    for x in own:blank.remove((0,x))
    for y in lens|{0}:miss.remove((0,y))
    UB=sum(v-a for v in DS.values())
    assert len(blank)==len(miss)==2*L-a-nhead-UB
    def init(c,x):
        assert 0<=x<L
        v=L-1-x if c else x;t,r=divmod(v,m)
        S,V=H[c,r]
        j=bisect_right(S,t)-1
        if j<0 or V[j][1]<=t:return None
        b,e,k,w=V[j]
        return k,w
    def cap(p):c,y=p;return y if c else L-1-y
    BS=sorted(miss,key=lambda p:(cap(p),p))
    AS=sorted(blank,key=lambda p:(not (p[0]==0 and p[1]%m==0 and p[1]//m<M*W[-1]),p))
    small=sum(cap(p)<m*Dlt for p in BS)
    if not small:rng.shuffle(AS)
    if small:
        assert all(c==0 and x%m==0 and x//m<M*W[-1] for c,x in AS[:small])
        z=AS[small:];rng.shuffle(z);AS[small:]=z
    # A direct comparison with the drop formula by lane.
    expect=set()
    for (c,r),(S,V) in H.items():
        for j in range(3):
            q=j+sum(e-b for b,e,k,w in V if b>=T and k<=j)
            if q<Dlt:
                x=m*(D-1-q)+r
                expect.add((c,L-1-x if c else x))
    assert set(BS[:small])==expect
    blocked={0,L-1}|{x for _,x in blank}|set(own)
    def hit(x):
        return any(z in blocked or dark(z) for z in range(x-4,x+5))
    moved={}; donors=Counter(); links={}; paid=set(); seenU=set(); doubles=set()
    def pay(child,parent,fee):
        c,x=child;t,y=parent
        assert child not in links and fee not in paid
        assert fee==((0,abs(x-y)) if c==t else (1,x+y))
        assert init(t,y) is not None and (t,y) not in moved
        links[child]=parent;paid.add(fee);donors[parent]+=1
    newheads={}
    def relocate(k,w,lane):
        for _ in range(100000):
            u=m*rng.randrange(U0+k,U0+DS[lane]-a)+lane
            v=u-m*k
            if u in seenU or v in seenU or (k and u+v in doubles):continue
            assert dark(u) and dark(v) and init(0,u) is None
            seenU.update((u,v))
            newheads[0,u]=k,w
            assert (0,v) not in paid;paid.add((0,v))
            if k:
                doubles.add(u+v)
                pay((0,v),(0,u+v),(0,u))
            return
        assert False
    for A,B in zip(AS,BS):
        ca,xA=A;cb,xB=B
        l=min(m*Dlt,cap(B))
        for tries in range(100000):
            x=rng.randrange((6*l+9)//10,7*l//10-m)
            if l==m*Dlt:x+=((xB-guard if cb else guard-xB)-x)%m
            if hit(x):continue
            k,w=init(0,x); assert w>=2
            s=x-m*k
            assert 99*x<=100*s<=100*x
            e=(1,xB-x) if cb else (0,xB+x)
            if ca:plus=xA<L-10*m*Dlt
            else:plus=not (15*m*Dlt<=xA<=21*m*Dlt)
            d=(ca,xA+s if plus else xA-s)
            if any(hit(y) or abs(x-y)<5 for c,y in (d,e)):continue
            assert all(0<=y<L and init(c,y)[1]>=2 for c,y in (d,e)),(A,B,x,e,d)
            blocked.update((x,d[1],e[1]));break
        else:assert False,(A,B,l)
        moved[0,x]=(k,w)
        assert (0,x) not in donors
        relocate(k,w,rng.choice(bands))
        pay((0,x),e,B);pay(A,d,(0,s))
    R=sum(w*h for (k,w),h in ownerwidth.items())+sum(own.values())+3*sigma-(2*L-a-nhead-sigma)
    def scal():
        # Sum the *actual* undepleted quota ranks modulo 2 by compressed runs.
        z=sum(x*w for x,w in own.items()); count=[sum(own.values()),0]
        for (c,r),(S,V) in H.items():
            for b,e,k,w in V:
                z+=(e-b)*w*(r+c)
                count[c]+=(e-b)*w
        for sign,bk in ((-1,moved),(1,newheads)):
            for (c,x),(_,w) in bk.items():
                z+=sign*w*x; count[c]+=sign*w
        for (c,x),w in donors.items():
            z-=x*w;count[c]-=w
        return (z+count[0]*count[1])%2,sum(count)
    low=sum((e-b)*w for (c,r),(S,V) in H.items() if c for b,e,k,w in V)-sum(v for (c,x),v in donors.items()if c)
    if odd:
        par,_=scal();par^=((UB-len(seenU))*low)%2
        relocate(pending,3,9 if par else 24)
    assert set(blank)<=set(links)
    assert set(miss)<=paid
    assert paid==set(miss)|{(0,u)for u in seenU}|{(0,x-m*k)for (_,x),(k,w)in moved.items()}
    assert set(links)|set(newheads)==set(blank)|set(moved)|{(0,u) for u in seenU}
    assert len(links)+UB-len(seenU)==2*L-a-nhead-sigma
    assert all((0,w) not in moved and init(0,w) is None for w in own)
    assert not (set(links)&set(newheads))
    # Untouched dark positions are children at high 2U. Their parents have
    # even rank. Account simultaneously for every implicit debit.
    value,total=scal()
    assert total-(UB-len(seenU))==R
    # All implicit debit counts are high, and only affect the mixed term.
    low=sum((e-b)*w for (c,r),(S,V) in H.items() if c for b,e,k,w in V)-sum(v for (c,x),v in donors.items()if c)
    assert (value-(UB-len(seenU))*low)%2==0
    assert all(c or x not in own for c,x in links)

    def quota(i):
        x,c=divmod(i,2)
        if c==0 and x in own:return own[x]+int(x==0)
        if (c,x)in links:return 0
        if (c,x)in newheads:return newheads[c,x][1]
        if c==0 and dark(x):return 0
        k,w=init(c,x)
        t=donors[c,x]+int(c==0 and x%2==0 and dark(x//2) and x//2 not in seenU)
        assert w>=t
        return w-t
    def verify(c,x):
        i=2*x+c
        if quota(i):return
        assert 6<=i<2*L-7
        assert all(quota(i+j)>=2 for j in (-6,-5,-4,-3,-2,-1,1)),(c,x,i)
    # Only these ranks or the untouched dark-child bands can now be zero.
    for c,x in set(donors)|set(links)|set(blank)|{(0,x)for x in own}:
        verify(c,x)
    for r in bands:
        for t in range(U0,U0+DS[r]-a):
            y=m*t+r
            assert (0,2*y)not in moved
            assert init(0,2*y)[1]>=2
            assert quota(2*y)>=0
            if y not in seenU:verify(0,y)
    assert all(quota(i)>=2 for i in range(2*L-6,2*L))
    assert sum(ownerwidth.values())==nhead
    assert Counter(newheads.values())==Counter(moved.values())+Counter({(pending,3):sigma})
    return (2*L-1,nhead+sigma,len(miss),small,UB,2*L-a-nhead-sigma,len(doubles),R)
if __name__=='__main__':
    rows=[sample(i,bool(i&2),bool(i&1)) for i in range(4)]
    for row in rows:print(row)
    print('sum',tuple(map(sum,zip(*rows))))
