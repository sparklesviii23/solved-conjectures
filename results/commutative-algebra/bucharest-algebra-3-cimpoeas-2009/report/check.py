"""Finite controls for the interval construction. Standard Python only."""
from functools import lru_cache
from itertools import product

# Explicit submask generator, including zero.
def subsets(base):
    x=base
    while True:
        yield x
        if not x:break
        x=(x-1)&base

def lifts(X,A):
    return sum(1<<j for i,j in enumerate(A) if X>>i&1)

def join(*families):
    for terms in product(*families):
        yield (sum(t[0] for t in terms),sum(t[1] for t in terms))

@lru_cache(None)
def nonempty(n):
    if n==0:return ()
    N=(1<<n)-1
    def search(S):
        if not S:return []
        x=min(S,key=lambda a:(a.bit_count(),a))
        for y in subsets(N^x):
            if (x|y).bit_count()<(n+1)//2:continue
            block={x|z for z in subsets(y)}
            if block<=S:
                tail=search(S-block)
                if tail is not None:return [(x,x|y)]+tail
        return None
    return tuple(search(set(range(1,N+1))))

def NE(mask):
    A=[i for i in range(mask.bit_length()) if mask>>i&1]
    return [(lifts(l,A),lifts(h,A)) for l,h in nonempty(len(A))]

def two_hits(P,S):
    A,B,C=P&~S,S&~P,P&S
    if A.bit_count()>B.bit_count():A,B=B,A
    yield from join(NE(A),NE(B|C))
    yield from join(NE(C),[(0,B)])

def windows(n,q):
    return [sum(1<<((i+j)%n) for j in range(q)) for i in range(n)]

def marked(j,q,n):
    m=j+1; W=windows(n,q)
    for X in range(1,1<<n):
        if not all(X&w for w in W):continue
        P=sorted((i*m)%n for i in range(n) if X>>i&1)
        gaps=[v-u for u,v in zip(P,P[1:]+[P[0]+n])]
        if any(g%m==0 for g in gaps):continue
        U=X;inv=pow(m,-1,n)
        for u,g in zip(P,gaps):
            for h in range(m,g,m):U|=1<<((u+h)*inv%n)
        yield X,U

def guarded(j,q,n):
    W=windows(n,q);u=q+1
    X=(1<<u)-1;Y=X<<(u+q);H=((1<<n)-1)^X^Y
    for A in subsets(H):
        todo=[w for w in W if not w&A]
        if any(w&H==w for w in todo):continue
        K=[]
        for F in (X,Y):
            L=[w&F for w in todo if w&F]
            assert all(not w&(X^Y^F) for w in todo if w&F)
            P=min((l for l in L if l&(F&-F)),key=int.bit_count)
            S=min((l for l in L if l>>(F.bit_length()-1)),key=int.bit_count)
            assert all(l&P==P or l&S==S for l in L)
            K.append([(l,h|(F&~(P|S))) for l,h in two_hits(P,S)])
        yield from join([(A,A)],*K)

def verify(j,q):
    n=(j+1)*(q+1)-1
    W=windows(n,q)
    cover=bytearray(1<<n)
    for x,y in (marked(j,q,n) if j<=2 else guarded(j,q,n)):
        assert x&y==x and y.bit_count()>=q+j
        assert all(w&x for w in W)
        for z in subsets(y^x):
            assert not cover[x|z]
            cover[x|z]=1
    assert all(cover[x] or not all(w&x for w in W) for x in range(1<<n))
    return sum(cover)

def delete(X,n,q):
    word=list(range(n));F=0
    while len(word)>q:
        for i,k in enumerate(word):
            if X>>k&1 and all(not (X>>word[(i+h)%len(word)]&1) for h in range(1,q+1)):
                F|=1<<k
                bad={word[(i+h)%len(word)] for h in range(q+1)}
                word=[v for v in word if v not in bad]
                break
        else:break
    return F,word

if __name__=="__main__":
    for j in range(1,7):
        total=cases=0
        for q in range(1,9):
            n=(j+1)*(q+1)-1
            if n>17:continue
            total+=verify(j,q);cases+=1
        print("j =",j,"checks",cases,"hitting sets",total)
    for d,q in [(1,2),(2,2),(3,2),(3,3),(4,2)]:
        n=(d+1)*(q+1)-1
        for X in range(1<<n):
            if X.bit_count()<d:continue
            F,Y=delete(X,n,q)
            assert delete(F,n,q)==(F,Y)
            j=d-F.bit_count()
            assert j>=0 and len(Y)==(j+1)*(q+1)-1
            if j:
                S=sum(1<<k for k,i in enumerate(Y) if X>>i&1)
                assert all(w&S for w in windows(len(Y),q))
        print("deletion",d,q,"OK")
