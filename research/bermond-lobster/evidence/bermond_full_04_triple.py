"""Exact finite part of the isolated triple with arbitrary direct leaves.
Python 3. No input files; run with assertions enabled.
"""
from itertools import product
from functools import lru_cache

ST = ['aA','bB','aB','Ab','AB','ab']
def step(s,p,q):
    # p,q = ranks -3,...,1 encoded as 0,...,4.
    i,j='DaBAb'[p],'aDABc'[q]
    if i==j or i in s or j in s or not {'a','b'}<=set(s+i+j):
        return None
    nxt=(s+i+j).replace('a','').replace('b','').translate(str.maketrans('ABcD','abAB'))
    return next(t for t,r in enumerate(ST) if set(r)==set(nxt))

G=[[(i,j,t) for i,j in product(range(5),repeat=2)
    if (t:=step(s,i,j)) is not None] for s in ST]
assert (4,4,0) in G[0]
assert (0,0,1) in G[1] and (1,1,1) in G[1]
assert (4,4,3) in G[2] and (0,0,2) in G[3]

@lru_cache(None)
def visit(w,s,need):
    need &= ~(1<<s)
    if sum(w)<=1:
        if need:
            return False
        if not sum(w):
            return s in (0,1,4,5)
        i=w.index(1)
        return ((s==5 and i in (2,3)) or
                (s in (0,2) and i==4) or (s in (1,3) and i in (0,1)))
    for i,j,t in G[s]:
        r=list(w)
        r[i]-=1
        r[j]-=1
        if min(r)>=0 and visit(tuple(r),t,need):
            return True
    return False

def scalar(rows):
    rows=list(rows)
    C=sum(v for i,v in rows)
    return sum(v*((i+1)//2+(C-1)*(i%2)) for i,v in rows)%2

def five():
    count=0
    for a,d,b,c,e in product((1,2),(1,2,3),(1,2),(1,2),(1,2)):
        for u,v in [(0,0),(1,0),(2,0),(0,1),(0,2)]:
            w=(a+2*u,d,b,c,e+2*v)
            if scalar(zip(range(-3,2),w)):
                continue
            count+=1
            need=4 | (2 if d>=2 or u>=2 else 0) | (1 if v>=2 else 0)
            assert visit(w,5,need)
    print('five-rank cones',count)

# (A cut, A-low flag, placement vector).
cores=[
    (4,0,[0,6,3,7,1,5,4,2]),
    (4,0,[1,7,3,6,0,2,4,5]),
    (3,1,[0,7,2,6,5,4,3,1]),
    (3,1,[5,6,2,7,0,1,3,4]),
    (4,0,[2,8,3,6,0,1,4,5,7]),
    (4,1,[1,8,3,4,2,0,7,6,5]),
    (4,1,[5,0,8,3,7,2,1,6,4]),
]
def ranks(row):
    a,z,A=row
    n=len(A)
    assert sorted(A)==list(range(n)) and A[2] in (a-1,n-1)
    edges=[(0,1),(1,2),(2,3),(3,4),(0,5),(2,6),(4,7)]
    if n==9:
        edges.append((5,8))
    x=[i if i<a else i-a for i in A]
    r=[2*(j-1)-((i<a)^z) for i,j in zip(A,x)]
    ss=[]; cc=[]
    for i,j in edges:
        if (A[i]<a)==(A[j]<a):
            ss.append(abs(x[i]-x[j]))
        else:
            cc.append(x[i]+x[j])
    assert ss==[1] and sorted(cc)==list(range(1,n-1))
    return [r[i] for i in (0,4,5,6,7)]
def allcores():
    R=[ranks(t) for t in cores]
    for i,r in enumerate(R):
        assert sorted(x for j,x in enumerate(r) if i!=5 or j!=2)==(
             list(range(-3,2)) if i<5 else list(range(0 if i==5 else -1,4)))
    missed=[]
    for d in range(32):
        w=[(d>>i&1) or 2 for i in range(5)]
        if any(scalar(zip(r,w))==0 for r in R[:4]):
            continue
        missed.append(d)
        if d in (3,8):
            assert w[2]==2
            w[2]-=1
            assert not scalar(zip(R[4],w))
        else:
            assert d==31
            w[2]=0
            assert all(z==1 for z in w[:2]+w[3:])
            assert [w[R[5].index(j)] for j in range(4)]==[1,1,1,1]
            assert not scalar(zip(R[5],w))
            w[2]=2
            assert [w[R[6].index(j)] for j in range(-1,4)]==[1,1,1,2,1]
            assert not scalar(zip(R[6],w))
    assert missed==[3,8,31]
    print('cores',len(R),'parity vectors',32,'needed promotion',missed)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    five()
    allcores()

    samples=0
    for f,u,v,w in product([0,1],range(20),range(20),range(20)):
        T=[0]+[1]*(1+2*u)+[2]*(1+2*v)+[3]*(2*w)+([2,-1,3] if f else [3])
        C=len(T)
        X=[C-1-i//2 if i%2 else i//2 for i in range(C)]
        Y=[(C-1-x if i%2 else x)+(i+1)//2 for i,x in zip(T,X)]
        assert sorted(Y)==list(range(C))
        samples+=1
    print('separate high-rank formula samples',samples)
