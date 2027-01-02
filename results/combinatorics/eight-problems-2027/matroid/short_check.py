"""Cross-check arbitrary leg-pair marks against direct binary span counts."""
from itertools import combinations
from fractions import Fraction as F


def tables(k,weights,w):
    cols = [(1,w)] + [(2<<i | b,weights[i][b]) for i in range(k) for b in range(2)]
    base = 0
    planes = []
    lower = []
    for r in range(k-1,k+2):
        for subset in combinations(cols,r):
            span = {0}
            mass = 1
            for point,val in subset:
                if point in span:
                    break
                span.update({x^point for x in span})
                mass *= val
            else:
                if r==k+1:base += mass
                elif r==k:planes.append((span,mass))
                else:lower.append((span,mass))
    def counts(e,f):
        P = sum(m for h,m in planes if e not in h)
        Q = sum(m for h,m in planes if f not in h)
        I = sum(m for h,m in lower if e not in h and f not in h and (e^f) not in h)
        return I,P,Q,base
    return counts


def check(weights,w,e,f,counts):
    k = len(weights)
    X = [F(0)]*4
    T = [F(0)]*4
    p = [F(1),F((-1)**(e&1)),F((-1)**(f&1)),F(1)]
    W = F(w)
    scale = 1
    for i,(l,r) in enumerate(weights):
        j = ((e>>(i+1))&1) + 2*((f>>(i+1))&1)
        s = l+r
        X[j] += F(1,s)
        T[j] += F(l*r,s*s)
        p[j] *= F(l-r,s)
        W += F(l*r,s)
        scale *= s
    _,a,b,c = p
    r = [0,(b-c)/2,(a-c)/2,(a-b)/2]
    h = (1+a*b-a*c-b*c)/4
    O = [0,(1-b*c)/2,(1-a*c)/2,(1-a*b)/2]
    d = [W*x-t for x,t in zip(X,T)]
    g = range(1,4)
    delta = [t-(1-u*u)/4 for t,u in zip(T,p)]
    for j in g:
        L = (1-abs(p[j]))/2
        assert 0<=delta[j]<=min(d[j]**2,L**2+(d[j]+L)/7)
    P = d[1]+d[3]+O[2]
    Q = d[2]+d[3]+O[1]
    I = sum(X[i]*O[i] for i in g)
    I += sum(W*X[i]*X[j]-T[i]*X[j]-T[j]*X[i] for i,j in combinations(g,2))
    assert tuple(scale*x for x in (I,P,Q,W)) == counts(e,f)
    rhs = (d[3]+h)**2 + sum(delta[i]*delta[j] for i,j in combinations(g,2))
    rhs -= sum(delta[j]*r[j]**2 for j in g)
    assert P*Q-I*W==rhs and 8*P*Q>=7*I*W


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    n = 0
    for k in range(1,7):
        for weights in [[(1,1)]*k,[(1+(3*i)%7,2+(2*i)%5) for i in range(k)]]:
            for w in [0,3]:
                counts=tables(k,weights,w)
                for e,f in combinations(range(1,2<<k),2):
                    check(weights,w,e,f,counts)
                    n += 1
    print(n,"mark and weight choices passed exact span and parity checks.")
