# Sanity checks for dec14-caterpillar-bridge.md.
# Python 3, assertions enabled. The ring is Z[i]/m, i^2=-1.
from itertools import product


class C:
    def __init__(self,a,b=0):
        self.a,self.b=a,b
    def __add__(x,y):
        if type(y)==int:return C(x.a+y,x.b)
        return C(x.a+y.a,x.b+y.b)
    __radd__=__add__
    def __neg__(x):return C(-x.a,-x.b)
    def __sub__(x,y):return x+(-y)
    def __rsub__(x,y):return y+(-x)
    def __mul__(x,y):
        if type(y)==int:return C(x.a*y,x.b*y)
        return C(x.a*y.a-x.b*y.b,x.b*y.a+x.a*y.b)
    __rmul__=__mul__
    def __pow__(x,e):
        p=C(1)
        for _ in range(e):p=p*x
        return p
    def __mod__(x,m):return C(x.a%m,x.b%m)
    def exact3(x):
        assert x%3==C(0)
        return C(x.a//3,x.b//3)
    def inv(x,m):return C(x.a,-x.b)*pow(x.a*x.a+x.b*x.b,-1,m)%m
    def __eq__(x,y):return x.a==y.a and x.b==y.b
    def __repr__(x):return f'({x.a},{x.b})'


def roots(q,t):
    x=[q**i for i in range(4)]
    S=sum(x)
    def f(y):
        a=sum(r*s for i,r in enumerate(x)for s in x[i+1:])
        b=sum(q**i for i in range(3,7))
        return y**4-a*y**2-2*b*y-3*q**6
    # eta=-lambda, eta_small=-3 mod 9.
    assert f(C(3))%9==C(0)
    # w=(S+lambda)/3 lifts from 1+t, use P(-S+3w)/27=0 mod 9.
    roots=[]
    for a,b in product(range(3),repeat=2):
        w=(1+t+3*C(a,b))%9
        y=-S+3*w
        if f(y)%(27*9)==C(0):roots.append(y)
    assert len(roots)==1
    return x,S,C(3),roots[0]


def check(z):
    t=C(0,1)*z%3
    q=1+3*z
    X,S,ys,ya=roots(q,t)
    f=[x*(ys+x).inv(9)%9 for x in X]
    g=[-x*(ya+x).exact3().inv(9)%9 for x in X]
    w=1+t
    c=(-ya-1).exact3()%3
    W=[(S-x).exact3()%9 for x in X]
    def H(j):return t**2*C(2)*(w**j+(1-t)**j)%3
    def h(j):return C(1) if j==1 else H(j-2)
    count=0
    for r in range(2,8):
        base=None
        for gaps in product(range(1,4),repeat=r-1):
            v=W
            for d in gaps:
                for _ in range(d):
                    y=[x*u%9 for x,u in zip(X,v)]
                    p=sum(y)
                    v=[(u-p)%9 for u in y]
                v=[x*u%9 for x,u in zip(W,v)]
            K=sum(x*u for x,u in zip(f,v))%9
            G=sum(x*u for x,u in zip(g,v))%9
            assert K%3==h(r) and G%3==w**(r-1)%3
            if base is None:base=(K,G)
            dk=(K-base[0]).exact3()%3
            dg=(G-base[1]).exact3()%3
            J=H(r-2)-H(r-1)
            pk=(sum(gaps)-r+1)*J
            pg=(sum(gaps)-r+1)*c*w**(r-1)
            for j,a in enumerate(gaps,1):
                if a>1:
                    pk+=h(j)*h(r-j)
                    pg+=h(j)*w**(r-1-j)
            assert dk==pk%3 and dg==pg%3,(gaps,dk,dg,pk%3,pg%3)
            count+=1
    return count


def offdiag():
    seen=0
    for d in range(1,14):
        for w in product((0,1),repeat=d-1):
            j=[i for i,a in enumerate((1,)+w+(1,))if a]
            p=sum((-3)**(y-x) for x in j for y in j if x<y)
            assert 4*p!=3*len(j)
            seen+=1
    return seen


if __name__=='__main__':
    total=sum(check(C(a,b)) for a,b in product(range(3),repeat=2)if a or b)
    print(total,offdiag())
