"""Virtual terminal with two exterior long odd runs. Python 3, no packages."""
from random import Random
from collections import Counter

TABLE = """1 1 3 0 43602 YyyZKxX 0:y,3:b 120
2 1 0 0 36025 XbxyxYKZ 0:x,5:y,7:b 211
3 2 2 0 74302 YyyybyZKX 0:y,6:xxy,6:b 041
4 2 3 8 74205 YyyyxyZXbK 0:y,6:x 141
5 1 5 7 63402 YyyxyyZxxXxK 0:y,6:xxyy,6:xby,6:b 440
6 3 4 0 63802 YyybyZKxXx 0:y,5:b 231
7 1 3 7 63042 XyxxxZYyK 0:x,5:yyxx,5:ybx,5:b 320
8 1 5 7 63402 YyybyZxxXxK 0:y,5:xxyy,5:xby,5:b 331
9 2 3 8 76302 YyyyyyZxXK 0:y,6:xxy,6:b 150
10 4 2 10 94502 YyyybybyxbyXbZxK 0:y,8:b 264
11 2 4 0 63702 YyybyxZybKX 5:b 142
12 2 3 0 43072 XbxKbxyybZyyY 3:b 243
13 2 3 0 73064 XKxyxxyZyyY 0:x,6:b 340
14 2 0 0 27056 XyyxxxKyyYyZ 0:x,1:yyxxx,11:b 350
15 2 3 0 52704 yYyxyyKyyxxZxXx 9:b 560
16 2 4 0 52704 yYyxyyKyyxxZxXxx 9:b 660"""
def records():
    rows = {}
    for row in TABLE.splitlines():
        n,d,q,h,A,B,L,S = row.split()
        loops = [(int(p),w) for p,w in [u.split(':') for u in L.split(',')]]
        rows[int(n)] = int(d),int(q),int(h),tuple(map(int,A)),B,loops,tuple(map(int,S))
    return rows
T = records()
def stars(A):
    r,z,u,v,w=A
    return {1,r,z,u,v,w}
def col(a,q,A):
    r,z,u,v,w=A
    U=stars(A)
    assert len(U)==6 and min(U)>=0 and max(U)<a and q>=0
    return dict(X=(1,r,u),Y=(r,z,v),Z=(z,a+q,w),K=(r,)+tuple(sorted(set(range(a))-U)),
                x=(u,),y=(v,),b=(w,))
def scan(M,col,B):
    for sym in B:
        S=set(col[sym])
        assert len(S)==len(col[sym]) and M.isdisjoint(S)
        M=M|S
        assert 0 in M
        M={s-1 for s in M if s}
    return M
def finite():
    N=0
    for n,(d,q,h,A,B,loops,S) in T.items():
        a=d+6
        assert Counter(B)==Counter("XYZK"+"x"*S[0]+"y"*S[1]+"b"*S[2])
        f=col(a,q,A)
        assert scan(set(),f,B)==set(range(a))
        k=B.index('K')
        if h:
            assert 2<=h<=a
            assert all((i<h)==(i+t<h+k) for t,s in enumerate(B) for i in f[s])
        for j,loop in loops:
            assert 0<=j<=len(B) and set(loop)<=set("xyb") and loop
            M=scan(set(),f,B[:j])
            assert scan(M,f,loop)==M
            if h:
                if j<=k: assert all(i<h for s in B[:j]+loop for i in f[s]),(n,j,loop)
                else: assert all(i>=h for s in loop+B[j:] for i in f[s]),(n,j,loop)
            N+=1
    print("rows",len(T),"loops",N)
def choose(x,d,y,b):
    assert y>=d+2 and (b==1 or b>=4)
    if d==1: return 1 if x==1 else 2
    if b==1: return 4
    if x>=y+1: return 7
    if d==2:
        if x%2==0 and y>=4+x//2: return 3
        if x%2==1 and y>=5+x//2: return 9
        return {(1,4):11,(2,4):12,(3,4):13,(4,4):13,(3,5):14,(4,5):14,
                (5,5):14,(5,6):15,(6,6):16,(7,7):14}[x,y]
    if x>=3: return 8 if x%2 else 5
    if x==1: return 9
    return 6 if d==3 else 10

def lift(A,h,D):
    assert D>=0 and (h or not D)
    return tuple(i+(D if i>=h else 0) for i in A)
def virtual(x,d,y,b):
    if y<=d:
        A=lift((3,4,0,5,2),2,d)
        B='x'*(x-1)+'XKx'+'b'*(b-1)+'ZbY'+'y'*y
        return A,B,y+2,17
    if y==d+1:
        return (2,d+5,0,d+3,d+4),'x'*x+'XK'+'y'*d+'Yy'+'b'*b+'Z',0,18
    if b in (2,3):
        A=(d+3,d+4,0,d+2,d+5)
        B='x'*(x-1)+'XKx'+'y'*y+'Y'+'Z'+'b'*b
        return A,B,b,19
    n=choose(x,d,y,b)
    D,q,h,A,B,loops,(X,Y,U)=T[n]
    L={}
    if n in (3,9): L['xxy']=(x-X)//2
    if n in (5,8): L['xxyy']=(x-X)//2
    if n==7:
        L['yyxx']=(y-Y)//2
        L['ybx']=(y-Y)%2
    if n==14 and y==7: L['yyxxx']=1
    for s,k in zip("xyb",(x-X,y-Y,b-U)):
        L[s]=k-sum(v*w.count(s) for w,v in L.items())
    assert min(L.values())>=0 and {w for w,v in L.items() if v}<={w for j,w in loops},(x,d,y,b,n,L)
    ins=['']*(len(B)+1)
    for j,w in loops: ins[j]+=w*L.get(w,0)
    B=''.join(t+s for t,s in zip(ins,B+' '))
    return lift(A,h,d-D),B[:-1],q,n
def normal(x,d,y,q):
    if not q:
        return (d+3,d+4,0,d+2),'x'*(x-1)+'XKx'+'y'*y+'Y'
    j=q-2
    assert 0<=j<=min(d,y)
    A=lift((3,2,0,j+4),2,d-j)
    return A,'x'*(x-1)+'XKx'+'y'*j+'Y'+'y'*(y-j)
def full(x,d,y,b,Y,D,X):
    assert min(x,d,y,b,Y,D,X)>0
    if min(d,y)>min(D,Y): x,d,y,Y,D,X=X,D,Y,y,d,x
    A,B,q,n=virtual(x,d,y,b)
    assert q==0 or 2<=q<=min(d,y)+2
    a=d+6
    assert Counter(B)==Counter('XYZK'+'x'*x+'y'*y+'b'*b)
    F=col(a,q,A)
    edges=[(i,t) for t,s in enumerate(B) for i in F[s]]
    ar=D+5
    R,W=normal(X,D,Y,q)
    r,z,u,v=R
    assert z==ar-1-q
    assert Counter(W)==Counter('XYK'+'x'*X+'y'*Y)
    unused=set(range(ar))-{1,r,z,u,v}
    assert len(unused)==D
    G=dict(X=(1,r,u),K=(r,)+tuple(unused),Y=(r,z,v),x=(u,),y=(v,))
    edges+=[(a+ar-1-i,len(B)+len(W)-1-t) for t,s in enumerate(W) for i in G[s]]
    assert {i for i,t in edges}==set(range(a+ar))
    assert {t for i,t in edges}==set(range(len(B)+len(W)))
    assert len(edges)==a+ar+len(B)+len(W)-1
    assert {i+t for i,t in edges}==set(range(len(edges))), (x,d,y,b,Y,D,X,n,q,A,B,R,W,edges)
    return n,len(edges)
if __name__=='__main__':
    finite()
    rng=Random(101)
    M=Counter()
    E=0
    def check(x,d,y,b,Y,D,X):
        global E
        n,e=full(x,d,y,b,Y,D,X)
        M[n]+=1
        E+=e
    for x in range(1,14):
        for d in range(1,12):
            for y in range(1,14):
                for b in range(1,11):
                    h=min(d,y)
                    check(x,d,y,b,h+rng.randrange(7),h+rng.randrange(7),1+rng.randrange(13))
    for _ in range(2500): check(*(rng.randint(1,80) for _ in range(7)))
    assert set(M)==set(range(1,20))
    print("rows exercised",dict(sorted(M.items())))
    print("instances",sum(M.values()),"edges",E)
