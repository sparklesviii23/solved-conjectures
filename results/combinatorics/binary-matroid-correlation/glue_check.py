"""Check the three-group formulas by literal elimination in four coordinates."""
from itertools import product, permutations
from fractions import Fraction as F
from split_check import get_subsets, label, check_table
from random import Random


def direct(kinds):
    cols = []
    for j,k in enumerate(kinds):
        x = 2<<j
        cols.extend([[],[1],[x],[x^1],[1,x]][k])
    e,f = 2^8,4^8
    for cell,extra in enumerate(([e,f],[e],[f],[])):
        if len(cols)+len(extra)!=4:
            continue
        span = {0}
        for v in cols+extra:
            if v in span:
                break
            span.update({s^v for s in span})
        else:
            yield cell


def table(weights,r):
    T = [0]*5
    for A in get_subsets(list(weights)):
        j = label(A,1,2,r)
        if j>=0:
            s = 1
            for v in A:
                s *= weights[v]
            T[j] += s
    check_table(T)
    return T


def check(rows,lookup):
    actual = [0]*4
    for (i,j,k),cells in lookup.items():
        for cell in cells:
            actual[cell]+=rows[0][i]*rows[1][j]*rows[2][k]
    scale = 1
    X,Y,H,p,L,T = [],[],[],[],[],[]
    for i,z,u,g,s in rows:
        t = u+g
        X.append(F(i,t))
        Y.append(F(s,t))
        p.append(F(u-g,t))
        H.append(F(u*g,t*t))
        L.append(F(min(u,g),t))
        T.append(F(i*s-z*t,t*t))
        scale *= t
    a,b,c = p
    O = [(1-b*c)/2,(1-a*c)/2,(1-a*b)/2]
    r = [(b-c)/2,(a-c)/2,(a-b)/2]
    k = (1+a*b-a*c-b*c)/4
    W = sum(Y)
    d = [W*x-t for x,t in zip(X,T)]
    g = range(3)
    delta = [t-h for t,h in zip(T,H)]
    for j in g:
        assert 7*delta[j]<=min(7*L[j]**2+d[j]+L[j],8*d[j]**2+d[j]+H[j])
    P = d[0]+d[2]+O[1]
    Q = d[1]+d[2]+O[0]
    I = sum(X[i]*O[i] for i in g)
    ij = [(0,1),(0,2),(1,2)]
    I += sum(W*X[i]*X[j]-T[i]*X[j]-T[j]*X[i] for i,j in ij)
    assert [scale*x for x in (I,P,Q,W)] == actual, ([scale*x for x in (I,P,Q,W)],actual,rows)
    rhs = (d[2]+k)**2 + sum(delta[i]*delta[j] for i,j in ij)
    rhs -= sum(delta[j]*r[j]**2 for j in g)
    assert P*Q-I*W==rhs and 8*P*Q>=7*I*W
    assert L[0]*r[0]**2+L[1]*r[1]**2+H[2]*r[2]**2<=O[0]*O[1]


def main():
    lookup = {k:list(direct(k)) for k in product(range(5),repeat=3)}
    neg = table(dict.fromkeys([20,21,36,39,41,43,44,46,54,55],1),6)
    assert neg==[80,72,72,40,136]
    spike = table(dict.fromkeys([4,5,8,9,16,17,30,31],1),5)
    zero = [1,0,1,0,0]
    random = Random(107)
    pool = [neg,spike,zero,[1,0,0,1,0]]
    for _ in range(50):
        T = table({x:random.randrange(5) for x in range(1,8)},3)
        if T[2]+T[3]>0:
            pool.append(T)
    for rows in permutations((neg,spike,zero)):
        check(rows,lookup)
    for _ in range(1000):
        check(random.choices(pool,k=3),lookup)
    print("Three-group elimination, signs and parity checked on 1006 triples of tables.")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    main()
