"""Evaluate actual words over a prime field. No trace identities used in the rank."""
from math import comb
from random import Random

P = 1000003
rng = Random(125)

def mul(x,y):
    a,b,c,d=x
    e,f,g,h=y
    return ((a*e+b*g)%P, (a*f+b*h)%P, (c*e+d*g)%P, (c*f+d*h)%P)

def rank(rows):
    pivots = {}
    for row in rows:
        for i, t in enumerate(row):
            if not t:
                continue
            if i not in pivots:
                inv = pow(t,-1,P)
                pivots[i] = [(x*inv)%P for x in row]
                break
            for j in range(i,len(row)):
                row[j] = (row[j]-t*pivots[i][j])%P
    return len(pivots)

def weight(a,b):
    return 1+sum(((a-j)//2)*((b-j)//2) for j in range(min(a,b)-1))

def dim(d):
    return (d**4-(10 if d%2 else 4)*d*d+192*d+(201 if d%2 else 192))//192

def sample(d):
    a,b = [tuple(rng.randrange(P) for _ in range(4)) for i in range(2)]
    out = [[] for _ in range(d+1)]
    def walk(w,t,x):
        if not t:
            out[w].append((x[0]+x[3])%P)
            return
        walk(w,t-1,mul(x,a))
        walk(w+1,t-1,mul(x,b))
    walk(0,d,(1,0,0,1))
    return out

results = []
for d in range(1,12):
    sizes = [weight(d-w,w) for w in range(d+1)]
    data = [sample(d) for _ in range(max(sizes)+5)]
    ranks = [rank([row[w] for row in data]) for w in range(d+1)]
    assert ranks == sizes and sum(ranks) == dim(d)
    results.append(sum(ranks))
print("Trace ranks modulo",P,"for d = 1 to 11:",results)
for d in range(1,501):
    total = d+1+sum(comb(j+2,2)*(d-3-2*j) for j in range(d//2-1))
    assert total == dim(d)
print("Weighted monomial count matches the two polynomials through d = 500")
