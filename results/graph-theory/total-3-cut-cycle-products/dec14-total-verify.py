"""Independent finite diagnostics for total 3-cut complexes.

Python 3.10+, standard library only. Run without -O.
This enumerates Alexander-dual faces directly from graph adjacency.
No columns or cliques from the proof are used for enumeration.
Every nonzero elementary divisor is checked to be 1, using exact integers.
Finite examples supplement, but do not replace, the all-order proof.
"""
from collections import Counter
from itertools import combinations

def B(x): return x*(x-1)//2

def cycle(n): return [(i,(i+1)%n) for i in range(n)]

def path(n): return [(i,i+1) for i in range(n-1)]

def prod(n,F,m,G):
    return [(i*m+j,k*m+j) for i,k in F for j in range(m)]+[
        (i*m+j,i*m+l) for i in range(n) for j,l in G]

def bits(S):
    while S:
        t=S&-S
        yield t
        S-=t

def complex_from_graph(n,edges):
    adj=[0]*n
    for i,j in edges:
        adj[i]|=1<<j; adj[j]|=1<<i
    def compatible(U,k):
        # A new independent triple exists iff two old non-neighbors
        # of k are nonadjacent to one another.
        Q=U & ~adj[k]
        while Q:
            t=Q&-Q; Q-=t
            if Q & ~adj[t.bit_length()-1]:return False
        return True
    faces=[[0]]
    while faces[-1]:
        faces.append([A|1<<i for A in faces[-1] for i in range(A.bit_length(),n)
                      if compatible(A,i)])
    return faces[:-1]

def unit_rank(smaller,larger):
    # A basis column with a new unit pivot has zero in every older
    # pivot row. Subtracting it is a unimodular column operation.
    # If the residual matrix ever has no unit, fail rather than infer.
    assert len(set(smaller))==len(smaller)
    valid=set(smaller); basis={}; pending=[];steps=0
    def reduce(c):
        nonlocal steps
        while True:
            row=min((row for row in c if row in basis),
                    key=lambda row:basis[row][0],default=None)
            if row is None:break
            q=c[row]
            for a,b in basis[row][1].items():
                v=c.get(a,0)-q*b
                if v:c[a]=v
                else:c.pop(a,None)
            steps+=1
        if not c:return
        r=max((a for a,b in c.items() if abs(b)==1),default=None)
        if r is None:pending.append(c);return
        if c[r]<0:c={a:-b for a,b in c.items()}
        assert c[r]==1
        basis[r]=(len(basis),c)
    for U in larger:
        c={U^t:(-1 if j%2 else 1) for j,t in enumerate(bits(U))}
        assert all(a in valid for a in c)
        reduce(c)
    while pending:
        prev=pending; pending=[]
        for c in prev:reduce(c)
        assert len(pending)<len(prev),'non-unit residual matrix'
    return len(basis),steps

def verify(n,E,b):
    F=complex_from_graph(n,E)
    R=[0];steps=0
    for j in range(1,len(F)):
        r,w=unit_rank(F[j-1],F[j])
        R.append(r);steps+=w
    R.append(0)
    hom={j-1:len(f)-R[j]-R[j+1] for j,f in enumerate(F)
         if len(f)!=R[j]+R[j+1]}
    assert hom==({3:b} if b else {}),(n,b,hom,R,list(map(len,F)))
    # Check the primal 1-skeleton, and fill each missing triangle by a cone.
    U=(1<<n)-1
    forbidden={x for fs in F[-4:] for x in fs if x.bit_count()>=n-3}
    assert all(x.bit_count()==n-3 for x in forbidden)
    for x in forbidden:
        t=U^x
        assert any(all((x^i^j) not in forbidden for i in bits(t)) for j in bits(x))
    return sum(map(len,F)),sum(R),steps

def formula(n,m,kind):
    if n==3:return B(m-1)*(1 if kind=='K' else 4)
    if kind=='K':return m*m*B(n)-m*n*(n-2)+B(n-1)-m*(n in [4,5])
    g=n*(m-1)
    return B(g+2)-g-m*(n in [4,5])

def test(N=8,M=5):
    counts=Counter()
    for n in range(3,N+1):
        for m in range(3,M+1):
            for kind,G in [('K',list(combinations(range(m),2))),('P',path(m))]:
                E=prod(n,cycle(n),m,G);b=formula(n,m,kind)
                f,r,w=verify(n*m,E,b)
                counts.update(instances=1,faces=f,unit_pivots=r,steps=w)
                print(kind,n,m,b,f,r)
    # Additional independent examples of (1) over different base graphs.
    for v,F in [(5,cycle(5)),(6,path(6)),(6,[(i,j)for i in range(3)for j in range(3,6)]),
                (7,cycle(5)+[(3,5),(5,6),(6,4)]),(8,path(8)+[(0,3),(4,7)])]:
        def iscycle(U):
            d=Counter(i for f in F if set(f)<=set(U) for i in f)
            return all(d[x]==2 for x in U)
        h4=sum(map(iscycle,combinations(range(v),4)))
        c5=[set(U) for U in combinations(range(v),5) if iscycle(U)]
        assert all(len(A&B)<=3 for A,B in combinations(c5,2))
        for q in (2,3,4):
            e=len(F)
            b=q*q*B(e)-q*e*(v-2)+B(v-1)-q*(h4+len(c5))
            f,r,w=verify(v*q,prod(v,F,q,list(combinations(range(q),2))),b)
            counts.update(general=1,faces=f,unit_pivots=r,steps=w)
    print(counts)

if __name__=='__main__':test()
