"""Quadratic determinant and product inequalities for genuine basis losses."""
from poly2 import *

# Linear expressions are sums of coefficients times products of traces.
def times(p,q):
    return [(v*w,a+b) for v,a in p for w,b in q]
def addlin(*ps):return [a for p in ps for a in p]
def timesc(p,c):return [(c*v,w) for v,w in p]

def binary(i,j,h):
    # Assign P_h to j and its complement to i
    return [(1-2*al,((A[i],),)),(-al,((A[j],),)),(1,((A[j],h),)),(-1,((A[i],h),))]
def squareprice(i):
    return [(1,((A[i],),))]
def at(i,h):
    return [(1,((A[i],h),))]
def atc(i,h):
    # complementary rank-two plane eigenvalue
    return addlin(squareprice(i),[(-1,((A[i],),(i,h))),(-1,((A[i],h),))])
def det(i,j,k,h):
    # first P_h assigned to i. Restrict A_j,A_k to P_h^perp.
    g=addlin(at(i,h),timesc(addlin(squareprice(i),squareprice(j),squareprice(k)),-al))
    def tr(j):return addlin(squareprice(j),timesc(at(j,h),-1))
    def pair(j,k):
        return [(1,((A[j],A[k]),)),(-1,((A[j],h,A[k]),)),(-1,((A[k],h,A[j]),)),(1,((A[j],h),(A[k],h)))]
    def disc(j):return addlin(timesc(times(tr(j),tr(j)),Q(1,2)),timesc(pair(j,j),Q(-1,2)))
    return addlin(times(g,addlin(g,tr(j),tr(k))),pair(j,k),disc(j),disc(k))
def upper(i,j,h):
    # trace of B_ij A_h (B is the binary loss matrix)
    return [((1-2*al),((A[i],),(A[h],))),(-al,((A[j],),(A[h],))),
            (1,((A[j],A[h]),)),(-1,((A[i],A[h]),))]
def scalar(q,e,g=()):
    z={}
    for c,f in q:collect(0,e,f,g,c,z)
    return z

def low(i):
    return [(1,((LAMBDA[i],),))]
def bias(i):
    return addlin(squareprice(i),timesc(low(i),-2))
def axis(i,j):
    return addlin(at(i,j),timesc(low(i),-1),[(1,((LAMBDA[i],),(i,j)))])
def opposite(i,j):
    return addlin(atc(i,j),timesc(low(i),-1),[(1,((LAMBDA[i],),(i,j)))])
def inequalities(n):
    v=tuple(range(n))
    if os.getenv("DET","1")=="1":
        for i,j,k,h in product(v,repeat=4):
            if k>=j:yield ('det',i,j,k,h),det(i,j,k,h)
    if os.getenv("CROSS","1")=="1":
        for i,j,h in product(v,repeat=3):
            if i!=j:yield ('upper',i,j,h),upper(i,j,h)
        losses=[binary(i,j,h) for i,j,h in product(v,repeat=3) if i!=j]
        if os.getenv("FULL"):
            losses+=[at(i,j) for i,j in permutations(v,2)]
            losses+=[atc(i,j) for i,j in permutations(v,2)]
            if os.getenv("SPLIT","1")=="1":
                losses+=[h(i) for i in v for h in (low,bias)]
                if os.getenv("DIRECTION"):
                    losses+=[h(i,j) for i,j in permutations(v,2) for h in (axis,opposite)]
        for i,p in enumerate(losses):
            for j,q in enumerate(losses[:i+1]):
                yield ('cross',i,j),times(p,q)
def products(n):
    seen=set()
    for key,p in inequalities(n):
        for e in centers(n):
            col=scalar(p,e)
            if not col:continue
            u=tuple(sorted(col.items()))
            if u in seen:continue
            seen.add(u)
            yield (*key,e),1,[col]
def covariance(n):
    # Hermitian squares of the shifted costs, or real scalar evaluations.
    for e in centers(n):
        for kind in (0,1):
            if kind:
                ps=[[(1,())]]+[squareprice(i) for i in range(n)]+[at(i,j) for i,j in permutations(range(n),2)]
                ps+=[low(i) for i in range(n)]
                cols=[scalar(times(p,q),e) for i,p in enumerate(ps) for q in ps[:i+1]]
            else:
                ps=[(a,) for a in range(n)]+[(A[i],) for i in range(n)]+[()]
                cols=[scalar([(1,(a+b,))],e) for i,a in enumerate(ps) for b in ps[:i+1]]
            L=len(ps)
            for i in range(L):
                for j in range(i):
                    h=i*(i+1)//2+j
                    cols[h]={k:2*z for k,z in cols[h].items()}
            yield ('cov',kind,e),L,cols
