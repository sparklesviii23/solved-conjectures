"""Small exact checks for lifts.md and flags.md. Standard library only."""
from itertools import product, permutations, combinations, combinations_with_replacement
from math import factorial, prod
from random import Random

def independent(columns):
    span = {0}
    for x in columns:
        if x in span:
            return False
        span.update([x ^ y for y in span])
    return True

def basis(w, rank, marks=()):
    return sum(prod(w[x] for x in X)
               for X in combinations(w, rank-len(marks))
               if independent(X + marks))

def excess(w, rank, j):
    total = 0
    for X in combinations_with_replacement(w, rank+j):
        if any(independent(A) for A in combinations(X, rank)):
            total += factorial(rank+j)//prod(factorial(X.count(x)) for x in set(X))*prod(w[x] for x in X)
    return total  # multiplied by (rank+j)!

def combine(w, project):
    out = {}
    for x, v in w.items():
        y = project(x)
        out[y] = out.get(y, 0) + v
    return out

def prefix(w, F):
    reps = {0:0}
    d = [0]*4
    rows = []
    for x in F:
        if x>>2 in reps:
            return None
        add = {p ^ (x>>2): y ^ x for p,y in reps.items()}
        reps.update(add)
        for y in w:
            if y>>2 in add:
                d[y ^ add[y>>2]] += w[y]
        rows.append(d.copy())
    return rows

def check(w,k,balanced):
    w = {x:v for x,v in w.items() if v}
    B = basis(w,k+2,(1,2))
    if not B:
        return 0
    S = basis(w,k+2)
    P = [basis(w,k+2,(i,)) for i in [1,2,3]]
    L = combine(w,lambda x:x>>2)
    V1 = excess(L,k,1)
    V2 = excess(L,k,2)
    u = factorial(k+1)
    v = factorial(k+2)
    assert 3*B*V2*u*u <= 2*V1**2*v
    A = [0]*4
    K = [[0]*4 for _ in A]
    for F in permutations(w,k):
        D = prefix(w,F)
        if D is None:
            continue
        wt = prod(w[x] for x in F)
        d = list(map(sum,zip(*D)))
        for i in range(4):
            A[i] += wt*d[i]
            for j in range(4):
                K[i][j] += wt*(d[i]*d[j]+sum(row[i]*row[j] for row in D))
    assert sum(A)==V1 and sum(map(sum,K))==2*V2
    assert sum(K[i][j] for i,j in combinations(range(1,4),2))==v*S
    for i in (1,2,3):
        assert sum(A[j] for j in (1,2,3) if j!=i)==u*P[i-1]
        h = [1 if j in (0,i) else -1 for j in range(4)]
        G = sum(x*y for x,y in zip(A,h))
        GM, GG = (sum(K[x][y]*h[x]*z[y] for x,y in product(range(4),repeat=2))
                  for z in ([1]*4,h))
        assert G>=0 and 0<=GG<=GM
        lift = combine(w,lambda x:(x>>2)*2+(h[x%4]==-1))
        assert 2*excess(lift,k+1,1)*4 == 6*V2-(2*GM+GG)
        assert bool(G)==any(lift.get(2*x,0)!=lift.get(2*x+1,0) for x in L)
        if G==0:
            assert all(7*B*S<=8*P[i-1]*P[j-1] for j in (1,2,3) if j!=i)
    if balanced:
        assert P[0]==P[1] and B*S<=P[0]*P[1]
        assert all(7*B*S<=8*p*q for p,q in combinations(P,2))
    return 1

if __name__ == '__main__':
    count = 0
    for weights in product(range(3),repeat=4):
        count += check(dict(zip(range(4,8),weights)),1,False)
    for weights in product(range(3),repeat=6):
        w = {4+4*(i//2)+(i%2):v for i,v in enumerate(weights)}
        w.update({x^3:v for x,v in w.items()})
        count += check(w,2,True)
    R = Random(82977)
    for k in (2,3):
        for i in range(50):
            w = {x:R.randrange(1,10) for x in R.sample(range(4,4<<k),9)}
            count += check(w,k,False)
        for i in range(30):
            w = {4*R.randrange(1,1<<k)+R.randrange(2):R.randrange(1,10) for _ in range(6)}
            w.update({x^3:v for x,v in w.items()})
            if i>=15:
                # Preserve the projection by 1 while breaking translation symmetry by 3.
                for x in list(w):
                    if x%4==3:
                        w[x^1] = w.get(x^1,0) + w.pop(x)
            count += check(w,k,i<15)
    print(f"Verified list counts, flag moments and character inequalities for {count} spanning projections")
