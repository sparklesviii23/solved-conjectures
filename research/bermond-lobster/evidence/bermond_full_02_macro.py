"""Independent audits for 02_macro and 02_rootarms. Pure Python 3.10+.
Large instances check exact interval accounting and transversal hypotheses,
NOT a numerical threshold. Small witnesses use explicit matching instead.
"""
from collections import Counter
from random import Random

rng=Random(21417)
stats=Counter()

def lin(lo,hi):return (lo+hi-1)*(hi-lo)//2

class Set:
    """A signed sparse edit log of an interval."""
    def __init__(self,lo=0,hi=0):
        assert lo<=hi
        self.lo,self.hi,self.extra,self.holes=lo,hi,set(),set()
        self.n,self.s=hi-lo,lin(lo,hi)
    def __contains__(self,x):
        return x not in self.holes if self.lo<=x<self.hi else x in self.extra
    def drop(self,x):
        assert x in self
        if x in self.extra:self.extra.remove(x)
        else:self.holes.add(x)
        self.n-=1;self.s-=x
    def add(self,x):
        assert x not in self
        if x in self.holes:self.holes.remove(x)
        else:self.extra.add(x)
        self.n+=1;self.s+=x
    def ends(self):
        return min([self.lo,*self.extra]),max([self.hi-1,*self.extra])
    def audit(self):
        assert self.n==self.hi-self.lo+len(self.extra)-len(self.holes)
        assert self.s==lin(self.lo,self.hi)+sum(self.extra)-sum(self.holes)
    def fit(self,i,d):
        self.audit()
        lo,hi=self.ends()
        assert 200*max(i*d-lo,hi-i*d)<=101*(d-1)
        edit=abs(self.lo-i*d+(d-1)//2)+abs(self.hi-i*d-(d+1)//2)+len(self.holes)+len(self.extra)
        assert edit*10000<d
        stats['deviations']+=edit

def partition(lo,hi,sets,single=()):
    e=Counter({lo:-1,hi:1})
    for s in sets:
        s.audit()
        e[s.lo]+=1;e[s.hi]-=1
        for x in s.extra:e[x]+=1;e[x+1]-=1
        for x in s.holes:e[x]-=1;e[x+1]+=1
    for x in single:e[x]+=1;e[x+1]-=1
    assert not any(e.values())

def pressure(row):return row[0].s-row[1].s-row[2].s

def trades(left,right,gain,d,allow=lambda x,y:True):
    # Use .003 rather than .001 here to shorten numerical tests; still fits 1.01
    assert left.hi==right.lo
    cut=left.hi
    m=d//350
    n=(gain+m-1)//m
    assert n and gain//n>m//3
    w,j=divmod(gain,n)
    for i in range(n):
        r=w+(i<j)
        for _ in range(100):
            x=rng.randrange(cut-r,cut)
            y=x+r
            if x in left and y in right and allow(x,y):break
        else:raise RuntimeError
        left.drop(x);right.drop(y)
        left.add(y);right.add(x)
        stats['exchanges']+=1
        yield x,y

def close(rows,path,idx,d):
    # path[(src,dst)] records the adjacent pair implementing that transfer
    assert sum(map(pressure,rows))==0
    gains=[]
    for (i,j),p in path:
        assert gains==[] or i==gains[-1][1]
        gains.append((i,j,pressure(rows[i])+(gains[-1][2] if gains else 0)))
    assert gains[-1][1]==gains[0][0] and gains[-1][2]==0
    extra=d-min(z for i,j,z in gains)
    for (i,j,g),(_,p) in zip(gains,path):
        before=list(map(pressure,rows))
        for _ in trades(*p,g+extra,d):pass
        before[i]-=g+extra;before[j]+=g+extra
        assert before==list(map(pressure,rows))
    assert all(pressure(x)==0 for x in rows)
    for row,inds in zip(rows,idx):
        assert row[0].n==row[1].n==row[2].n and inds[0]==inds[1]+inds[2]
        for bank,i in zip(row,inds):bank.fit(i,d)
        stats['rows']+=1

def runhead(H,start,length):
    z=start;first=next(j for j in sorted(H,reverse=True)if H[j])
    diff=Set(z-first,z+length);seq=[];used=0
    for j in sorted(H,reverse=True):
        r=min(length,H[j]);H[j]-=r;length-=r;used+=j*r
        if r:
            if seq:
                for i in range(z-seq[-1][1],z-j):diff.drop(i)
            z+=r;seq.append((z,j))
    assert length==0
    for i in range(z-seq[-1][1],z):diff.drop(i)
    assert diff.n==z-start and diff.s==lin(start,z)-used and len(diff.holes)==first
    return diff,seq,used

def choose(x,y,z,sign=1):
    lo=max(x.lo,y.lo+sign*z);hi=min(x.hi,y.hi+sign*z)
    assert lo<hi
    for _ in range(200):
        h=rng.randrange(lo,hi)
        if h in x and h-sign*z in y:
            x.drop(h);y.drop(h-sign*z)
            return h,h-sign*z,z
    raise RuntimeError

def occ(a,H,kind):
    # H is remaining fleet. At least .59d will be at zero.
    Z=59*(H//4)//100+100*a
    D=Counter({0:Z})
    rest=H-Z
    if kind==0:return Counter({0:H})
    if kind==1:return Counter({0:Z,a-1:rest})
    if kind==2:return Counter({0:H-a,a-1:a})
    for j in range(a-1,1,-1):
        c=rng.randrange(rest+1);D[j]=c;rest-=c
    D[1]=rest
    return D

def gap(q):
    if not q:return 0,set()
    # Compact direct/reserved fixture instead of the enormous constants of 02_mass.
    # R=q+1: direct x=q/2 at j=1 pays q; other x in order pay 0..q-1.
    m=q//2+1
    Q={2*x-q-(x>q//2)for x in range(q+1)if x!=q//2}
    assert len(Q)==q and sum(Q)==-q//2 and not m%2
    return m,Q

def four(a,q,kind):
    m,Q=gap(q)
    d=10**14+4*rng.randrange(1000)+1
    A=(d+1)//2;g=40*a+2*rng.randrange(17);h=4*d+g
    H=occ(a,h,kind)
    u=max(k for k in H if H[k])
    ell=(h-q+m)//2;t=(h-q-m)//2;B=A+ell;J=A+t;V=B+J-1
    s=t-d;L=B+d
    D0,_,_=runhead(H.copy(),L,6*d//5)
    e=sum(2*j<9*d for j in D0.holes)
    n4=2*d+1+m-u+q+e;n7=h-n4
    D,seq,C=runhead(H,L,n4)
    E,_,P=runhead(H,L+n4+s,n7)
    assert not sum(H.values()) and sum(2*j<9*d for j in D.holes)==e
    E4=D.holes.copy();E7=E.holes.copy()
    u=len(E4);w=len(E7);P+=C
    b=d+m-u;c=s-w
    f=[s+e,d+m-e,d,d+1,b+q+e,s,c+u-e,s+w-1]
    k=A;L0=[]
    for r in f:L0.append(Set(k,k+r));k+=r
    assert k==A+2*h-q
    t1,t2,t3,h4,h5,t6,h7,h8=L0
    Z=[Set(A,A+d),Set(A+d,J),Set(J,L-u),Set(L+n4,L+n4+s-w)]
    z1,z2,z3,z6=Z
    X=[V+r for r in Q]
    for x in X:h5.drop(x)
    exc=[]
    for j in sorted(E4):
        exc.append(choose(*((h5,t1) if 2*j<9*d else (h7,t2)),j))
    for j in sorted(E7):exc.append(choose(h8,t1,j))
    heads=h4.s+h5.s+h7.s+h8.s+sum(X)+sum(x for x,y,z in exc)
    base=3*heads-2*lin(A,k)-sum(X)
    assert 2*base==d*(g-6*e+6*u-6)+g*g-3*g*(m+q+e-u+1)+3*(m+q)**2+3*(m+q)*(e-u+1)+q
    z=2*d+((base-P+4*d)%3)
    z2.drop(z);exc.append(choose(h4,t6,z,-1))
    rows=[(h4,t3,z1),(h5,t2,z3),(h7,t1,z6),(h8,t6,z2)]
    M=sum(map(pressure,rows))
    assert M==base-P+2*z and M>0 and not M%3
    def label(x):return next(j for last,j in seq if x<last)
    def allow(y,x):
        j=label(x)
        return y-j in z3 and y-j not in D
    for y,x in trades(t3,h4,M//3,d,allow):
        j=label(x);z3.drop(y-j);z3.add(x-j);D.drop(x-j);D.add(y-j)
    cycle=[((1,0),(h4,h5)),((0,3),(z1,z2)),((3,2),(h7,h8)),((2,1),(t1,t2))]
    close(rows,cycle,[(4,3,1),(5,2,3),(7,1,6),(8,6,2)],d)
    partition(A,k,L0,X+[v for x,y,z in exc for v in (x,y)])
    partition(A,k,Z+[D,E],[z for x,y,z in exc])
    assert all(x.ends()[0]>=B for x in (h4,h5,h7,h8,t3,t6))
    assert all(x.ends()[1]<B for x in (t1,t2))
    assert all(x.ends()[1]<J for x in (z1,z2))
    assert all(x.ends()[0]>=J for x in (z3,z6,D,E))
    for x,y,z in exc:assert x>=B and abs(x-y)==z and (y<B)==(z>=J)
    stats['macro']+=1
    stats['explicit holes']+=u+w

def three(n):
    d=10**14+1+4*rng.randrange(1000);A=(d+1)//2
    k=n-1;g=40*k+rng.randrange(13)
    b=d;c=d+g;h=2*b+c
    E=A+2*h+k
    T=A+b+c+k
    labels=[0];cols=[0];edges=[]
    for i in range(1,n):
        p=rng.randrange(i)
        base=3*d//4+(1-cols[p])*d
        for x in range(base,base+4*k):
            if x not in labels and abs(x-labels[p])not in edges:
                labels.append(x);edges.append(abs(x-labels[p]));cols.append(1-cols[p])
                break
        else:raise RuntimeError
    def split(s,hole):
        b=A+s+sum(x<A+s for x in hole)
        assert not any(A+s<=x<b for x in hole)
        L=Set(A,b);R=Set(b,T)
        for x in hole:(L if x<b else R).drop(x)
        assert L.n==s
        return L,R
    t1,t2=split(b,labels[1:])
    z1,z2=split(c+1,edges)
    width=[c+1,b,b,b-1]
    u=T;ls=[]
    for r in width:ls.append(Set(u,u+r));u+=r
    assert u==E
    h3,t4,h5,h6=ls;z4=Set(t4.lo,t4.hi)
    base=3*(h3.s+h5.s+h6.s)-2*lin(A,E)
    assert 2*base==d*(-g-8*k-6)+g*g-2*g*k-2*k*k
    N=base+sum(labels)+sum(edges)
    zz=next(i for i in range(d-5*k,d+5*k)if i in z1 and (N+2*i)%3==0)
    z1.drop(zz)
    x,y,z=choose(h3,t4,zz,-1)
    rows=[(h3,t2,z1),(h5,t1,z4),(h6,t4,z2)]
    M=sum(map(pressure,rows));assert M==N+2*z and M<0
    for i,j in trades(h3,t4,-M//3,d,lambda i,j:j in z4):
        z4.drop(j);z4.add(i)
    close(rows,[((2,1),(h5,h6)),((1,0),(t1,t2)),((0,2),(z1,z2))],
          [(3,2,1),(5,1,4),(6,4,2)],d)
    partition(A,E,[t1,t2,h3,t4,h5,h6],labels[1:]+[x,y])
    partition(A,E,[z1,z2,z4,h3,h5,h6],edges+[z,x])
    stats['root']+=1

def large():
    rng.seed(21417)
    for a in (2,3,6):
        for q in (0,6,14):
            for k in range(4):four(a,q,k)
    for n in range(2,9):three(n)
    print('large',dict(stats))

def exactly(X,Y,Z,B,J,limit=20000):
    X,Y,Z=map(sorted,(X,Y,Z));n=len(X)
    assert n==len(Y)==len(Z)
    pos=[0]*(3*n)
    edges=[]
    windows={z:2*n+i for i,z in enumerate(Z)}
    for i,x in enumerate(X):
        for j,y in enumerate(Y):
            z=abs(x-y)
            if z not in windows or (y<B)!=(z>=J):continue
            v=(i,n+j,windows[z])
            e=1<<len(edges)
            edges.append((v,x,y,z))
            for a in v:pos[a]|=e
    def rec(covered,avail):
        nonlocal limit
        limit-=1
        if limit<0:return None
        if not covered:return []
        left=covered;s=1<<30
        while left:
            p=left&-left;left-=p
            opt=pos[p.bit_length()-1]&avail
            cnt=opt.bit_count()
            if cnt==0:return None
            if cnt<s:
                s=cnt;choices=opt
                if s==1:break
        while choices:
            v=choices&-choices;choices-=v
            (i,j,k),x,y,z=edges[v.bit_length()-1]
            r=rec(covered^(1<<i)^(1<<j)^(1<<k),avail&~(pos[i]|pos[j]|pos[k]))
            if r is not None:return r+[(x,y,z)]
        return None
    return rec((1<<(3*n))-1,(1<<len(edges))-1)

def macro_ex(A,H,q=0,cap=5000):
    m,Q=gap(q);h=sum(H.values())
    assert h%2==0
    d=2*A-1;ell=(h-q+m)//2
    B=A+ell;J=B-m;V=B+J-1;L=B+d
    E=A+2*h-q;R=q+1 if q else 0
    owners=sorted(H.elements(),reverse=True)
    O=set(V+i for i in Q)
    word=[i//2 if i%2==0 else A-1-i//2 for i in range(A)]
    for n4 in range(max(1,h//2-2),h//2+5):
        L7=L+n4+J-A-d
        heads=list(range(L,L+n4))+list(range(L7,E))
        if len(set(heads))!=h or min(heads)<B or not O.issubset(heads):continue
        HD=dict(zip(heads,owners))
        lengths={x-j for x,j in HD.items()}
        if len(lengths)!=h or min(lengths)<J:continue
        source=set(range(A,E))
        tx=source-set(heads);tz=source-lengths;hx=set(heads)-O
        # Defect divisible by two for any signs.
        if (sum(hx)-sum(tx)-sum(tz))%2:continue
        deg=exactly(hx,tx,tz,B,J,cap)
        if deg is None:continue
        e=list(zip(word,word[1:]))+[(j,x+R)for x,j in HD.items()]
        for x,y,z in deg:
            assert abs(x-y)==z and (y<B)==(z>=J)
            e.append((x+R,y+R*(y>=B)))
        for z in range(R):
            if z==q//2:e.append((1,B+z))
            else:e.append((V+R+2*z-q-(z>q//2),B+z))
        assert sorted(abs(x-y)for x,y in e)==list(range(1,E+R))
        assert {x for edge in e for x in edge}==set(range(E+R))
        return (n4,sum(y>x for x,y,z in deg),len(e),deg)

def root_ex(A,P,direct,cap=5000):
    # Old A-vertex central bunch of (A-1)/2 arms, explicitly labeled.
    assert A in (3,5,7)
    arm={3:[(2,1)],5:[(4,1),(2,3)],7:[(6,1),(2,5),(4,3)]}[A]
    def check(A,arm):return sorted([x for x,y in arm]+[abs(x-y)for x,y in arm])==list(range(1,A))
    if not check(A,arm):
        from itertools import permutations
        arm=next(list(zip(c[::2],c[1::2]))for c in permutations(range(1,A))if check(A,list(zip(c[::2],c[1::2]))))
    d=2*A-1;h=direct;k=len(P)-1;b=d;c=h-2*b
    L=A+b+c+k;E=A+2*h+k
    heads=set(range(L,L+c+1))|set(range(L+c+1+b,E))
    tx=set(range(A,E))-heads;tz=tx.copy()
    edge=[]
    for j,p in enumerate(P):
        if j==0:labels=[0];continue
        good=[x for x in sorted(tx)if abs(x-labels[p])in tz and x<L and abs(x-labels[p])<L]
        if not good:return
        x=rng.choice(good)
        tx.remove(x);tz.remove(abs(x-labels[p]))
        labels.append(x);edge.append((x,labels[p]))
    if (sum(heads)-sum(tx)-sum(tz))%2:return
    sol=exactly(heads,tx,tz,0,E,cap)
    if sol is None:return
    e=edge+[(0,x)for x,y in arm]+arm+[(0,x)for x in heads]+[(x,y)for x,y,z in sol]
    assert sorted(abs(x-y)for x,y in e)==list(range(1,E))
    assert {x for a in e for x in a}==set(range(E))
    return (len(e),labels,sol)

def small():
    z=Counter()
    for A in (3,4,5):
        for q in (0,2,6):
            for p in range(1,A):
                t=2*A-1
                for h in range(4*t,4*t+12,2):
                    H=Counter({0:h//2,p:h//2})
                    if p>1:
                        H[1]=h//7;H[p]-=H[1]
                    out=macro_ex(A,H,q)
                    if out:
                        z['macro']+=1;z['direct']+=bool(q);z['edges']+=out[2]
                        z['three owners']+=len(H)>2;break
    for k in range(3,10):
        P=[0]+[rng.randrange(j)for j in range(1,k+1)]
        for trial in range(30):
            out=root_ex(5,P,27+trial%3)
            if out:z['root']+=1;z['edges']+=out[0];break
    assert z==Counter({'macro':17,'direct':8,'edges':1629,'three owners':12,'root':7})
    print('small',dict(z))

if __name__=='__main__':small();large()

