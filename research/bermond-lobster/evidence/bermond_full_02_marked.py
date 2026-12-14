"""02_marked: detached packet and mixed short/long gap replay.
Standard Python 3.10+, run with assertions. The main ladder is explicit
on all non-X positions, using X implicitly at every other slot. Long
segments are checked in symbolic coordinates, not physically expanded.
"""
from collections import Counter,defaultdict
from random import Random
from itertools import product

def packet(V,A,z,t,a):
    if A:P=[-2,1,1,2,2,3,3,4,-3]
    elif z<=0:
        P=[[-1,1,1,2,2,3,-2],
           [-a-1,1,-1,2,1,3,2,4,-2],
           [-10,1,-1,3,-2,5,1,4,3,6,2,2,-a-2]][t]
    else:
        P=[[-2,2,1,3,-1],
           [-2,2,1,4,2,5,-1,3,-a-3],
           [-11,2,-2,4,-1,5,1,6,2,3,-a-3]][t]
    out=[(0,v) if j%2 else (1,V+v)for j,v in enumerate(P)]
    L=max(P[1::2])+1;R=V+max(P[::2])+1
    assert sorted(P[1::2])==list(range(1+int(z>0),L))
    assert sorted(v for v in P[::2]if v>=0)==list(range(1,R-V))
    assert len(set(out))==len(P) and P[0]<0 and P[-1]<0
    assert sum(y<0 for y in P[::2])==t+2
    scores=[x+y for (i,x),(j,y) in zip(out,out[1:])]
    if A:scores.append(V)
    if z:scores.append(V+z)
    want=list(range(V,L+R-1))+[V-j for j in [a,9][:t]]
    if z<0:want.append(V+z)
    if A:want.append(V-1)
    assert sorted(scores)==sorted(want) and len(set(scores))==len(want)
    return out,L,R

def layout(seq,dist,dX,dY,heads,neg,case,flip,move):
    # Sites X,Y have names 0,1. None denotes a unit short edge,
    # an integer denotes the residue of an independent long edge.
    m=len(seq);n=m+dX+dY+20
    gaps=list(zip(seq,seq[1:]))
    short={tuple(sorted(g))for g,l in zip(gaps,dist) if l is None}
    J=len(short)
    long=[(a,b,r)for (a,b),r in zip(gaps,dist) if r is not None]
    assert long
    A=int((0,1) in short)
    Z=next((i for i in range(2,m)if (0,i) in short and (1,i) in short),None)
    E=int(Z is not None)
    z=(-1-int(case=='ZD' and flip) if Z in neg else 1) if E else 0
    low=[i for i in seq if i not in (0,1,Z)]
    x=sum((0,i)in short for i in low)
    h=sum(i in neg for i in low)
    def t(i):return 2-heads[i]%2 if i is not None and heads[i] else 0
    T=sum(map(t,low))
    r=[4+(v-int(0 in (a,b)))%2 for a,b,v in long]
    r[0]+=600*n;W=sum(r)
    mix=(heads[1]-W-J+E+A+(z<0)-dY+x-T)%2
    s,p=(0,2-mix) if case=='P' else (2-mix,0)
    if case=='All' and (sum(heads)-s+h+(z<0))%4==2:s+=2
    V=W+J-E-h+dX+dY+2*s+p+t(Z)
    assert 599*n<=V<=606*n
    total=sum(heads)-s+h+(z<0)
    M=(total-1)//2;P=total-M
    X,Y=(0,0),(1,V)
    at={0:X,1:Y}
    a=5+int(case=='ZH' and flip)
    S,L,R=packet(V,A,z,t(Z),a)
    edges=list(zip(S,S[1:]))
    occupied={y for c,y in S if c and y<V}
    own={};first={};promo=set();pairs=defaultdict(list)
    def assign(i,c,d):
        assert 0<d<=(M,P)[c] and (c,-d)not in own,(i,c,d)
        own[c,-d]=i
        if i>=0 and i not in first:first[i]=c,-d
    def extra(t,j):
        assert 0<=j<V and j not in occupied
        occupied.add(j);edges.append((t,(1,j)))
    if E:
        at[Z]=0,z
        if z<0:assign(-Z,0,-z)
        for d in [a,9][:t(Z)]:assign(Z,0,d)
    # Select distinct site ranks greedily. The same nominal
    # choices support both scalar options.
    rnd=Random((m+len(short))*802+sum(seq[j]*(j+7)for j in range(m)))
    raw={};used=set()
    for i in low:
        prev=seq[seq.index(i)-1] if seq.index(i) else None
        adj=prev in raw and tuple(sorted((i,prev))) in short
        while True:
            j=rnd.randint(20*n+1,80*n-1)*(-1 if i in neg else 1)
            if any(abs(j-k)<15 for k in raw.values()):continue
            if adj and any(abs(abs(j-raw[prev])-k)<5 for k in used):continue
            break
        raw[i]=j
        if adj:used.add(abs(j-raw[prev]))
        v=j-int(case=='LD' and i==low[0] and flip)
        at[i]=1,v
        if v<0:
            assign(-i,1,-v)
            if (0,i)not in short:assign(1,0,V-v)
        else:
            assert v not in occupied;occupied.add(v)
    targets=set();depths=set()
    for i in low:
        for j in range(t(i)):
            while True:
                sig=rnd.randint(180*n+1,220*n-1)
                b=V-sig-raw[i]
                if all(abs(sig-y)>=5 for y in targets)and all(abs(b-y)>=5 for y in depths):break
            targets.add(sig);depths.add(b)
            sig+=int(case=='LH' and i==low[0] and j==0 and flip)
            b=V-sig-at[i][1]
            assign(i,1,b);assign(1,0,V+b)
    edges.extend((at[i],at[j])for i,j in short)
    for j in range(dX):extra(X,j)
    for j in range(n,n+dY):extra(Y,j)
    for l in range(1,s+1):
        i=120*n+4*l+int(case=='E' and l==1 and flip)
        j=390*n+8*l+int(l==1 and move)
        extra(X,i);extra((1,i),j)
    for l in range(1,p+1):
        H=1,-(2*l+2+int(l==1 and flip))
        promo.add(H);extra(H,255*n+8*l+int(l==1 and move))

    covered={u+v for (a,u),(b,v)in edges if a!=b}
    for j in range(V):
        if j not in covered:assign(1,0,V-j)
    l=0
    if E:
        l=(heads[Z]-t(Z))//2
        I=set(range(3*V+10,3*V+10+l))
        I2={j-z for j in I}
        for j in I|I2:
            assign(Z if j in I else 1,1,j)
            assign(Z if j in I2 else 1,0,V+j)
    tY=W+J-E-A-(z<0)+s+p+dY-x+T+2*min(l,abs(z))
    assert tY==Counter(own.values())[1] and tY<=610*n
    assert tY%2==heads[1]%2 and heads[1]>=tY+4
    index=5*V+l
    for i in sorted(low+[1],key=lambda i:at[i][1]):
        for _ in range((heads[i]-(tY if i==1 else t(i)))//2):
            assign(i,1,index);assign(i,0,index+at[i][1])
            pairs[i].append((1,-index));index+=1
    assert total-len(own)==heads[0]-s
    assert Counter(own.values())==Counter({**{i:heads[i] for i in range(1,m)},**{-i:1 for i in neg}})
    assert all((1,-i)not in own for i in (1,3,4,5,6,P-1,P))
    edges.extend((u,at[i])for u,i in own.items()if i>=0)
    cross=[i+j for (a,i),(b,j)in edges if a!=b]
    same=[abs(i-j)for (a,i),(b,j)in edges if a==b]
    crossed={i for a,i in own if a}
    unfilled={-i for a,i in own if not a}
    assert sorted(cross)==sorted(crossed)+list(range(L+R-1))
    assert len(same)==len(set(same)) and set(same)<=unfilled
    missing=sorted(unfilled-set(same))
    assert len(missing)==W and max(missing)<=3*V
    assert min(sum(v%2==h for v in missing)for h in (0,1))>=m
    # For (2) all weights are odd except the entries in even.
    # In P choose originally odd >=3 widths at slots 4,5,6.
    even=promo.copy()
    if case=='M':even.add((1,-P+flip))
    if case=='Y':even.add(pairs[1][flip])
    if case=='E':even.update(u for u,i in own.items()if i==1)
    if case=='LD':even.add(at[low[0]])
    if case=='ZD':even.add(at[Z])
    if case=='LH':even.add(first[low[0]])
    if case=='ZH':even.add(first[Z])
    assert all(j<0 for _,j in even)
    e=(total-len(even))%2;delta=P-M
    mark=M*(M+e)-(delta==2)
    mark-=sum(-j-delta if c else -j-1+e for c,j in even)
    # Prepare joint residues; erase the packet length on gap zero.
    poles=[(1,j)for j in range(V)if j not in occupied]
    assert len(poles)==W-len(long)-1
    portions=[];now=L+R-1
    for j,(i,k,v)in enumerate(long):
        u=at[i];w=at[k];c=int(0 in (i,k))
        goal=v-(len(S)-1 if j==0 else 0)
        bit=u[1]+w[1]+(goal-r[j]-c)//2+c*now
        if not j:bit+=S[0][1]+S[-1][1]
        portions.append((u,w,goal%4,bit%2,r[j]))
        now+=c
    need=(sum(missing)-sum(bit for _,_,_,bit,_ in portions))%2
    return mark%2,need,(L,R,poles,portions,missing,S)

def segment(L,R,x,y,a):
    c=2-x[0]-y[0]
    assert 0<=c<=1
    w=x[1]-(L,R)[x[0]]+y[1]-(L,R)[y[0]]
    q=2-c
    bias=q*(q+1)//2+w-a
    v=max(2,-bias,bias+2*a-2*q+2)
    v+=(v-bias)%2
    u=v+q
    t=(v+bias)//2
    assert 0<=t<t+a<u
    g=u+v
    length=g+1
    assert (x[1]+y[1]+(length-1-c)//2+c*(L+R-1)-a)%2==0
    if g.bit_length()<1024 or DEEP:
        assert u*(u-1)+v*(v-1)+w-2*t-a==g*(g-3)//2
    assert 4*t==(u-v)**2+u+v+2*w-2*a
    return L+u,R+v,length

def lengths(data):
    L,R,poles,portions,missing,S=data
    odd=[a for a in missing if a%2];even=[a for a in missing if not a%2]
    rem=len(odd)-sum(u[3]for u in portions)
    assert not rem%2 and rem>=0
    for i,(x,y,goal,pi,r)in enumerate(portions):
        bonus=min(rem,(r-pi)//2*2);rem-=bonus
        used=0
        for j in range(r):
            if not i and not j:z=S[0]
            elif j<r-1:z=poles.pop()
            else:z=y
            a=(odd if j<pi+bonus else even).pop()
            L,R,g=segment(L,R,x,z,a)
            used+=g
            x=S[-1] if not i and not j else z
        assert used%4==goal
    assert not(odd or even or poles or rem)
    return len(missing),(L+R).bit_length()

def trials(repeats=3,exercise=True):
    rnd=Random(19262)
    K=count=height=0
    for mode in ('plain','adj','bare','neg'):
        choices=['P','M','E','Y','LH','LD','All']
        if mode in ('bare','neg'):choices+=['ZH']
        if mode=='neg':choices+=['ZD']
        for rep,case in product(range(repeats),choices):
            m=6+rep%3
            seq=list(range(m))
            if mode=='plain':seq[:4]=[0,2,3,1]
            if mode in ('bare','neg'):seq[:3]=[0,2,1]
            if rep%2:seq=seq[::-1]
            dist=[None]*(m-1)
            far=[j for j,(x,y) in enumerate(zip(seq,seq[1:])) if max(x,y)>=4]
            rnd.shuffle(far)
            for j in far[:1+rep%len(far)]:dist[j]=rnd.randrange(4)
            neg={i for i in range(3,m)if rnd.randrange(2)}
            low=[i for i in seq if i>=2+int(mode in ('bare','neg'))]
            if mode=='neg':neg.add(2)
            if case=='LD':neg.add(low[0])
            dX=rnd.randrange(4);dY=rnd.randrange(4)
            n=m+dX+dY+20
            heads=[8000*n+rnd.randrange(4),620*n+rnd.randrange(4)]+[rnd.randrange(14)for _ in range(m-2)]
            if case=='LH':heads[low[0]]=1+rep%4
            if mode in ('bare','neg'):heads[2]=[0,1,8,7,2][rep%5]+int(case=='ZH')
            a=(seq,dist,dX,dY,heads,neg,case)
            s,q,D=layout(*a,0,0)
            if case=='All':assert s==0
            else:
                h,y,T=layout(*a,1,0)
                assert h+s==1
                if s:q,D=y,T
            h,y,T=layout(*a,s,1)
            assert h==0 and y+q==1
            if exercise and (rep==0 or case in ('ZH','ZD')):
                C,Q=lengths(T if q else D)
                count+=C;height=max(height,Q)
            K+=1
        print('done',mode,K,count,height,flush=True)
    return K,count,height


from array import array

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


def physical(V,A,z,t,a,l):
    # A small direct independent realization per row. All quotas one;
    # below-threshold geometries only, no use of asymptotic growth.
    X=0,0;Y=1,V;Z=0,z
    M=6*V+l+3
    S,L,R=packet(V,A,z,t,a)
    E=list(zip(S,S[1:]))
    if A:E.append((X,Y))
    else:E.extend([(X,Z),(Z,Y)])
    used={v for i,v in S if i}
    tab={(0,-j):X for j in range(1,M+1)}
    tab.update({(1,-j):X for j in range(1,M+2)})
    if z<0:del tab[Z]
    for w in [a,9][:t]:tab[0,-w]=Z
    I=set(range(3*V+10,3*V+10+l));I2={j-z for j in I}
    for j in I|I2:
        tab[1,-j]=Z if j in I else Y
        tab[0,-V-j]=Z if j in I2 else Y
    cross={i+j for (p,i),(q,j)in E if p!=q}
    for j in range(V):
        if j not in cross:tab[0,j-V]=Y
    E.extend(tab.items())
    paid={abs(i-j) for (p,i),(q,j)in E if p==q}
    poles=[]
    for j in range(V):
        if j in used:continue
        if (j in cross or V-j in paid):poles.append((1,j))
        else:
            E.append((Y,(1,j)))
            paid.add(V-j)
    if not poles:
        y,x=E.pop()
        assert y==Y
        poles.append(x);paid.remove(V-x[1])
    unpaid=sorted(set(range(1,M+1))-paid,reverse=True)
    assert len(unpaid)==1+len(poles)
    for u,v in [(Y,S[0])]+list(zip([S[-1]]+poles,poles)):
        a0=unpaid.pop()
        c=2-u[0]-v[0]
        w=u[1]-(L,R)[u[0]]+v[1]-(L,R)[v[0]]
        q=2-c
        bias=q*(q+1)//2+w-a0
        b=max(2,-bias,bias+2*a0-2*q+2)
        b+=(b-bias)%2
        h=b+q;o=(b+bias)//2
        assert c==0
        B=array('i',range(h+b))
        ii=b+R-1-u[1];jj=b+R-1-v[1]
        B.extend(array('i',[-1])*(max(ii,jj)-b+1))
        B[h+ii],B[h+jj]=h+jj,h+ii
        x,y=h-1-o,h-1-o-a0
        B[x],B[y]=y,x
        E.append(((0,L+o),(0,L+o+a0)))
        for i,j in finish(B,h,h+b):
            E.append(((0,L+h-1-i),(1,R+b-1-j)))
        L+=h;R+=b
    C=2*M+1;N=L+R+2*C
    def label(q):
        i,v=q
        return R-1-v if i else R+2*C+v
    edges=[(label(x),label(y)) for x,y in E]
    ladder=[(1,-j)for j in range(1,M+2)]+[(0,-j)for j in range(M,0,-1)]
    edges.extend((label(h),R+M+C-j)for j,h in enumerate(ladder))
    assert len(edges)==N-1
    assert sorted(abs(i-j)for i,j in edges)==list(range(1,N))
    adj=defaultdict(set)
    for i,j in edges:
        assert 0<=i<N and 0<=j<N
        adj[i].add(j);adj[j].add(i)
    todo=[0];seen=set()
    while todo:
        k=todo.pop()
        if k in seen:continue
        seen.add(k);todo.extend(adj[k]-seen)
    assert len(seen)==N
    return N-1
def small():
    n=nc=0
    for V in range(13,16):
        for z,t,a,l in product([-2,-1,1],range(3),(5,6),[0,1,4]):
            nc+=physical(V,0,z,t,a,l);n+=1
        nc+=physical(V,1,0,0,5,0);n+=1
    print('physical',n,nc)

import sys
DEEP='--deep' in sys.argv
if __name__=='__main__':
    small()
    print('profiles / segment equations / max bit count',trials(5))
