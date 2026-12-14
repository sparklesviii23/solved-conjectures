"""Finite checks for 02_freearms. Requires 02_macro.py as macro.py.
No effective threshold is inferred. Python 3.10+ with assertions on.
"""
from macro import Set,Counter,rng,stats,partition,pressure,lin,trades,runhead,choose,close,gap

def greedy(n,mode):
    G=[set() for v in range(n)]
    for i in range(1,n):
        j=0 if mode==0 else i-1 if mode==1 else rng.randrange(i)
        G[i].add(j);G[j].add(i)
    order=list(range(n));rng.shuffle(order);b=rng.randrange(1,n+1)
    X=order[0]; parent={X:None}; todo=[X]
    for v in todo:
        for u in G[v]-parent.keys():
            parent[u]=v;todo.append(u)
    labels={X:0};hull={X};Z=set()
    def add(v):
        if v in labels:return
        W=[labels[w] for w in G[v] if w in labels]
        assert 0<=len(W)<=2
        for x in range(0,16*(5*len(labels)+1),16):
            ed={abs(x-y)for y in W}
            if x in labels.values() or len(ed)<len(W) or ed&Z:continue
            labels[v]=x; Z.update(ed);return
        raise AssertionError
    for i,v in enumerate(order):
        if v not in hull:
            y=v
            while y not in hull:
                hull.add(y);y=parent[y]
            add(y)
        add(v)
        assert labels[v]<=256*(i+1)
    assert len(labels)==n and len(Z)==n-1 and max(labels.values())<1024*n
    H=sorted([rng.randrange(1,10**15) for i in range(b)],reverse=True)
    main={labels[x]:h-h//2 for x,h in zip(order,H)}
    pref=0
    for j in range(max(main)):
        pref+=main.get(j,0)
        assert pref>=100*(j+1)
    stats["greedy"]+=1;stats["old vertices"]+=n

def base(a0,K,step):
    d0=2*a0-1; v=(2*3**K-1)*d0;A=a0+2*v
    points=[];lo=a0;hi=A
    for i in range(K+1):
        d=2*lo-1
        V=hi-(3*d+1)//2
        for j in range(d):
            u=j-lo+1;t=2*j%d-j
            if i<K:
                points.extend([(V+d+u+t,d+u),(V-d+u+t,V+u)])
            else:
                assert hi-lo==2*d
                points.append((2*d+u+t,d+u))
        lo+=d;hi-=3*d
    points.sort()
    X={x for x,y in points}; assert len(X)==len(points)==v
    U=set(range(a0,A))
    assert X|{y for x,y in points}==X|{abs(x-y)for x,y in points}==U
    f=step+1
    owners=sorted((rng.randrange(1+(j%f))for j in range(v)),reverse=True)
    first=[];second=[];kept=set()
    for j,(x,y) in zip(owners,points):
        if x-j in X:
            first.append(x-j);second.append(abs(x-y));kept.update((x,y))
    assert all(r<s for r,s in zip(first,first[1:]))
    assert len(set(first+second))==len(kept)==2*len(first)
    assert len(U-kept)==len(U-set(first+second))<=2*f*(2*K+1)
    stats["base"]+=1;stats["arms"]+=v;stats["discarded"]+=v-len(first)

def aperture(a,kind,q,real):
    # Controlled compressed fixture: arbitrary old missing roles except
    # distinct occupied small owner labels (multiples of 16 in real mode).
    d=10**14+4*rng.randrange(1000)+1; A=(d+1)//2; m,Q=gap(q)
    p=9*a+3
    step=16 if real else 1
    supp=list(range(0,a,step))
    I=set(range(1,8*a+1))-set(supp)
    while len(I)<p:I.add(rng.randrange(8*a+1,A))
    Z=set(range(1,p//2+1))
    while len(Z)<p:Z.add(rng.randrange(p//2+1,A))
    g=16*p+8*a+2*rng.randrange(17);h=4*d+g
    b0=2*p-a
    special=[rng.choice(supp)for _ in range(b0)]
    H=Counter({j:1000*a for j in supp})
    if kind==0:H[0]=h-b0;H=Counter({0:h-b0})
    elif kind==1:H[supp[-1]]+=h-b0-sum(H.values())
    elif kind==2:
        H[0]=h//2-b0-1000
        H[supp[-1]]+=h-b0-sum(H.values())
    else:
        for j in supp:H[j]=(h-b0)//len(supp)
        H[0]+=h-b0-sum(H.values())
    assert sum(H.values())==h-b0 and min(H.values())>0
    u=max(H);original=H.copy()
    ell=(h-q+m)//2;t=(h-q-m)//2;B=A+ell-p;J=A+t-p;V=B+J-1
    s=t-d;L=B+d
    D0,_,_=runhead(H.copy(),L,6*d//5)
    e=sum(2*j<9*d for j in D0.holes)
    n4=2*d+1+m-u+q+e-3*b0;n7=h-b0-n4
    M=L+n4+s+b0;end=M+n7
    D,seq,C=runhead(H,L,n4)
    E,_,P=runhead(H,M,n7)
    assert end==A+2*h-q-p and not sum(H.values()) and sum(2*j<9*d for j in D.holes)==e
    E4=D.holes.copy();E7=E.holes.copy()
    u=len(E4);w=len(E7);P+=C+sum(special)
    b=d+m-u-b0-p+a
    promoted=[];used=set();V0=I.copy()
    def promote(z,lo,hi):
        for y in range(lo,hi+1):
            if y not in V0 or y+z in used or (real and not y%16):continue
            assert M<=y+z<end
            promoted.append((y+z,y,z));used.add(y+z);V0.remove(y);return
        raise AssertionError((z,lo,hi))
    for j,z in enumerate(sorted(E7,reverse=True)):
        r=end-1-z
        assert r==j+sum(original[x]for x in original if x<=j) and r>=100*(j+1)
        if z>=M:promote(z,1,min(r,4*a))
        else:promote(z,a,4*a)
    for z in range(M-2*a,M-a-w):promote(z,4*a,8*a)
    assert len(promoted)==a
    cut=M+s+b0-a+u-e
    for x in sorted(used):
        if x<cut:cut+=1
    widths=[s+b0-a+e,b+u-e,d,d-b0-p+1,b+q+e,s+b0,cut-M,n7-cut+M]
    k=A;L0=[]
    for r in widths:L0.append(Set(k,k+r));k+=r
    assert k==end
    t1,t2,t3,h4,h5,t6,h7,h8=L0
    ZZ=[Set(A,A+d-b0-p),Set(A+d-b0-p,J),Set(J,L-u),Set(L+n4,M-w)]
    z1,z2,z3,z6=ZZ
    X=[V+r for r in Q]
    for x in X:h5.drop(x)
    exc=promoted.copy()
    for x,y,z in promoted:
        (h7 if x<cut else h8).drop(x)
        if z not in E7:z6.drop(z)
    first=[]
    both=[(y,None)for y in V0]+[(None,z)for z in Z]
    assert len(both)==b0
    for owner,(y0,z0)in zip(special,both):
        while True:
            x=rng.randrange(L-4*d//10,L-3*d//10)
            if x not in t3 or x-owner not in z3:continue
            if y0 is not None:
                y,z=y0,x-y0
                assert x-owner!=z
                if z not in z3:continue
                z3.drop(z)
            else:
                y,z=x-z0,z0
                if y not in t3:continue
                t3.drop(y)
            t3.drop(x);z3.drop(x-owner)
            first.append(x-owner);exc.append((x,y,z));break
    for j in sorted(E4):
        exc.append(choose(*((h5,t1) if 2*j<9*d else (h7,t2)),j))
    heads=h4.s+h5.s+h7.s+h8.s+sum(X)+sum(x for x,y,z in exc)
    assert heads==(h-b0)*L+lin(0,h-b0)+(s+b0)*n7+sum(i+j for i,j in zip(first,special))
    base=3*heads-2*lin(A,k)-sum(I)-sum(Z)-sum(X)
    z=2*d+((base-P+4*d)%3)
    z2.drop(z);exc.append(choose(h4,t6,z,-1))
    rows=[(h4,t3,z1),(h5,t2,z3),(h7,t1,z6),(h8,t6,z2)]
    defect=sum(map(pressure,rows))
    assert defect==base-P+2*z and defect>0 and not defect%3
    def label(x):return next(j for last,j in seq if x<last)
    def allow(y,x):
        j=label(x)
        return y-j in z3 and y-j not in D
    def check():
        old=Set(0,A);oldD=Set(1,A)
        for i in I:old.drop(i)
        for i in Z:oldD.drop(i)
        partition(0,k,L0+[old],X+[v for x,y,z in exc for v in (x,y)])
        partition(1,k,ZZ+[D,E,oldD],first+[z for x,y,z in exc])
        assert all(x.ends()[0]>=B for x in (h4,h5,h7,h8,t3,t6))
        assert all(x.ends()[1]<B for x in (t1,t2))
        assert all(x.ends()[1]<J for x in (z1,z2))
        assert all(x.ends()[0]>=J for x in (z3,z6,D,E))
        for x,y,z in exc:assert x>=B and abs(x-y)==z and (y<B)==(z>=J)
        for x,y,z in rows:assert x.n==y.n==z.n
    check()
    stats["apertures"]+=1;stats["upper holes"]+=w;stats["special"]+=b0
    if real:return
    for y,x in trades(t3,h4,defect//3,d,allow):
        j=label(x);z3.drop(y-j);z3.add(x-j);D.drop(x-j);D.add(y-j)
    cycle=[((1,0),(h4,h5)),((0,3),(z1,z2)),((3,2),(h7,h8)),((2,1),(t1,t2))]
    close(rows,cycle,[(4,3,1),(5,2,3),(7,1,6),(8,6,2)],d)
    check()
    stats['balanced']+=1

if __name__=="__main__":
    for n in [2,3,5,10,20,30,40,50,60,80,90,100,110,140]:
        for i in range(6):greedy(n,i)
    for k in range(4):
        for step in (2,10,50,80):base(10*step+1,k,step)
    for a in (17,33,50,81,129):
        for kind in range(4):
            for q in (0,6):aperture(a,kind,q,True)
    print("structural",dict(stats))
    for k in range(4):aperture(3,k,6*(k%2),False)
    print("all",dict(stats))
