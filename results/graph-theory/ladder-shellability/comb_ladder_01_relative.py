"""Finite replay of the relative-shelling construction, not a finite-size proof.
Run with Python 3.10+ and assertions enabled; no third-party libraries.
"""
from collections import Counter, defaultdict
from itertools import combinations

def bits(z):
    while z:
        x=z&-z
        yield x
        z-=x

def graph(m,left,right):
    root=1<<(2*m)
    g={root:left|(right<<(2*m-2))}
    for i in range(2*m):
        g[1<<i]=(1<<(i^1)) | ((1<<(i-2)) if i>=2 else 0) | ((1<<(i+2)) if i+2<2*m else 0)
    for u in bits(g[root]):g[u]|=root
    return g

def connected(z,g):
    todo=seen=z&-z
    while todo:
        i=todo&-todo
        nxt=g[i]&z&~seen
        todo=(todo-i)|nxt
        seen|=nxt
    return seen==z

def masks(Z,m,t):
    return (1,)+tuple((Z>>(2*i))&3 for i in range(m))+(t,)

def word(Z,m):
    return ''.join('.abX'[(Z>>(2*i))&3] for i in range(m))

def bit(i,row):return row<<(2*i-2)

def pend(q,interior=0):
    return [j for j in range(1+interior,len(q)-1-interior)
            if q[j]==3 and q[j-1]==q[j+1] and q[j-1] in (1,2)]

def arm(q):
    a=q.index(0)
    b=len(q)-1-q[::-1].index(0)
    for I in [range(1,a),range(len(q)-2,b,-1)]:
        if len(I)<2:continue
        for r,i in enumerate(I):
            if q[i]!=3:
                return I.start,r,bit(i if not r else I[r-1],q[i])
    raise AssertionError(q)

def replay(m,t,d,stats):
    h=2*m-d-2
    root=1<<(2*m)
    X=root-1
    both=graph(m,3,3)
    one=graph(m,1,t)
    P={sum(c)for c in combinations(bits(X),d)if not connected(root+sum(c),both)}
    U={sum(c)for c in combinations(bits(X),d+1)if connected(root+sum(c),one)}
    active=set()
    for B in P:
        for u in bits(X^B):
            if B+u in U:active.add(B+u)
    pending=active.copy()
    processed=set()
    order=[]
    def play(B,Y,kind):
        actual={B+u for u in bits(X^B) if B+u in pending}
        assert B in P and B not in processed and actual==Y, (
            m,t,d,kind,word(B,m),[word(z,m)for z in Y],[word(z,m)for z in actual])
        assert len(Y) in (1,2)
        if len(Y)==2:
            a,b=Y
            T=a|b
            assert all(T-u in U for u in bits(T))
            assert all(T-u-v not in processed for u,v in combinations(bits(T),2))
        pending.difference_update(Y)
        processed.add(B)
        order.append(B)
        stats[kind]+=1
    groups=defaultdict(set)
    fixed=[]
    late=[]
    blind=[]
    wide=[]
    for z in active:
        q=masks(z,m,t)
        if q.count(0)>1:
            wide.append((*arm(q),z))
            continue
        if 0 in q:
            i=q.index(0)
            if h==3 and i==2 and q[1]==1:
                j=next(j for j in range(3,m+1)if q[j]!=3)
                late.append((-j,z))
                continue
            c=q[i-1]&q[i+1]
            if not c:
                blind.append((*arm(q),z))
                continue
            w=bit(i,2 if c==3 else c)
        else:
            junctions=[i for i in range(1,m)if q[i]&q[i+1]==0]
            if not junctions:
                j=pend(q,1)[0]
                fixed.append((z,bit(j,q[j-1])))
                continue
            i,=junctions
            w=bit(i,3-q[i])
        groups[z+w].add(w)

    def key(T):
        q=masks(T,m,t)
        s=tuple(i for i in range(1,m+1)if q[i]!=3)
        return s,tuple(q[i]for i in s)
    for T in sorted(groups,key=key):
        q=masks(T,m,t)
        s=key(T)[0]
        assert len(s)==h>=3 and all(a&b for a,b in zip(q,q[1:]))
        A=set()
        for j,i in enumerate(s):
            if q[i-1]&q[i+1] and (q[i-1]&q[i+1]!=3 or q[i]==2):
                if not(h==3 and i==2 and q[1]==1):
                    A.add(('C',j,bit(i,q[i])))
            if q[i-1]==3 and q[i-2]!=q[i]:
                A.add(('L',j,bit(i-1,q[i])))
        assert {w for _,_,w in A}==groups[T],(m,t,d,word(T,m),A,groups[T])
        def principal(j):
            i=s[j]
            return ('C',j,bit(i,q[i])) if q[i-1]!=3 else ('L',j,bit(i-1,q[i]))
        def compatible(a,b):
            return a[1]!=b[1] and not(a[0]==b[0]=='C' and abs(s[a[1]]-s[b[1]])==1)
        def link(a,b,kind):
            assert a in A and b in A and compatible(a,b)
            assert a[2]!=b[2] and T-a[2] in pending
            Y={T-a[2],T-b[2]}&pending
            play(T-a[2]-b[2],Y,kind)
        marks=pend(q)
        if not marks:
            first=principal(0)
            last=principal(h-1)
            link(first,last,'robust')
            for a in sorted(A-{first,last}):
                link(a,first if compatible(a,first) else last,'grow')
        else:
            for a in sorted(A):
                ty,j,w=a
                available=[k for k in marks if not (ty=='C' and abs(k-s[j])==1)
                           and not (ty=='L' and k==m and s[j]==m-1)]
                if available:
                    k=available[0]
                    play(T-w-bit(k,q[k-1]),{T-w},'pivot')
            for a in sorted(A,key=lambda a: a[1]==1 and h==3):
                ty,j,w=a
                if T-w not in pending:continue
                if ty=='L':
                    b=principal(0)
                elif j>=2:
                    b=principal(0)
                elif j+2<h:
                    b=principal(h-1)
                else:
                    assert h==3 and j==1
                    b=principal(0)
                assert T-b[2] not in pending,(m,d,t,word(T,m),a,b)
                link(a,b,'attach')
    for z,w in sorted(fixed):
        play(z-w,{z},'fixed')
    for neg,z in sorted(late):
        i=-neg
        q=masks(z,m,t)
        play(z-bit(i if i==m else i+1,q[i]),{z},'late')
    for name,F in [('blind',blind),('wide',wide)]:
        for _,_,w,z in sorted(F):
            play(z-w,{z},name)
    assert not pending
    stats['P']+=len(P)
    stats['active']+=len(active)
    stats['instances']+=1
    return order+sorted(P-processed)

def main(M=8):
    stats=Counter()
    for m in range(4,M+1):
        for t in (1,2):
            for d in range(1,2*m-4):
                replay(m,t,d,stats)
        print(m,dict(sorted(stats.items())),flush=True)
if __name__=='__main__':
    import sys
    main(int(sys.argv[1])if len(sys.argv)>1 else 8)
