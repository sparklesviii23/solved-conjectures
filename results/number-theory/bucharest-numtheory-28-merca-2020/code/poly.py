# minimal multivariate polynomials over Q: dict {(ek,eI,ex): Fraction}
from fractions import Fraction as Fr
V3=('k','I','x')
def P(d): return {m:c for m,c in d.items() if c!=0}
def const(c): return P({(0,0,0):Fr(c)})
K=P({(1,0,0):Fr(1)}); I=P({(0,1,0):Fr(1)}); X=P({(0,0,1):Fr(1)})
def add(*ps):
    r={}
    for p in ps:
        for m,c in p.items(): r[m]=r.get(m,0)+c
    return P(r)
def mul(*ps):
    r=const(1)
    for p in ps:
        s={}
        for m1,c1 in r.items():
            for m2,c2 in p.items():
                m=tuple(a+b for a,b in zip(m1,m2)); s[m]=s.get(m,0)+c1*c2
        r=P(s)
    return r
def sc(c,p): return P({m:Fr(c)*v for m,v in p.items()})
def neg(p): return sc(-1,p)
def sub(p,q): return add(p,neg(q))
def pw(p,e):
    r=const(1)
    for _ in range(e): r=mul(r,p)
    return r
def subs(p,var,q):  # substitute variable index var by polynomial q
    r={}
    for m,c in p.items():
        mm=list(m); e=mm[var]; mm[var]=0
        t=mul(P({tuple(mm):c}),pw(q,e)); r=add(r,t)
    return r
def ev(p,k,i,x): return sum(c*Fr(k)**m[0]*Fr(i)**m[1]*Fr(x)**m[2] for m,c in p.items())
