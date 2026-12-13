from fractions import Fraction as Q
from itertools import combinations
def roots(seq):
    return [1/t for t in seq[::-1] if t>1]+seq
def clip(q):
    return min((a*b,1) for a,b in zip(q,q[1:]))
def canon(x):
    y=tuple(1-w for w in reversed(x))
    return min(z[i:]+z[:i] for z in [x,y] for i in range(3))
def vertices(r):
    # domain [0,1]^3, r*x_i+x_{i+1}=1 and box walls
    S=set()
    for i in range(3):
        for j in (0,1):
            t=[Q(0)]*3;t[i]=Q(1)
            S.add((*t,Q(j)))
        for k in r:
            t=[Q(0)]*3;t[i]=k;t[(i+1)%3]=Q(1)
            S.add((*t,Q(1)))
    def cross(a,b):
        x,y,z=a[:3];u,v,w=b[:3]
        return y*w-z*v,z*u-x*w,x*v-y*u
    out=set()
    for a,b,c in combinations(sorted(S),3):
        U=cross(b,c)
        den=sum(x*t for x,t in zip(a,U))
        if not den:continue
        X=tuple((a[-1]*x+b[-1]*y+c[-1]*z)/den for x,y,z in zip(U,cross(c,a),cross(a,b)))
        if min(X)<0 or max(X)>1:continue
        out.add(canon(X))
    return sorted(out)
def extreme(x,seq):
    return tuple(min((k*a+b/k)/2 for k in seq) for a,b in zip(x,[1-t for t in x[1:]+x[:1]]))
def knots():
    return [Q(t,100) for t in [100,102,105,109,115,123,136,157,191,250,375,700,1400]]
