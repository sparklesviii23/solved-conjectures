"""Exact separating observables that already lie in both Gram column spans."""
from span import *
from fractions import Fraction as Q
def functional(d,p):
    return sum(d[3][k]*v for k,v in p.items())
def check(tag,S):
    print("model",tag)
    d=measures(tag)
    g=m.I
    E=[(1,1,0),(2,1,0),(1,2,0),(1,1,1)]
    for j in range(5):
        row=[term(e,g) for e in E]
        assert all(S.in_span(a) for a in row)
        h=sum(a*functional(d,b) for a,b in zip([9,-1,-1,-7],row))/6
        if j<4:assert h==0
        else:assert h>Q(3,10000)
        print("moment",j,"identity residual",h)
        g=g*m.xx
    def mark(r,func):
        X=term((r,0,0),m.I)
        G=func(r)
        assert S.in_span(X) and S.in_span(G)
        den=functional(d,X)
        assert den>0
        return G,den,functional(d,G)*Q(56,81)/den
    for func in [mnu,mcol]:
        label="nu" if func==mnu else "collision"
        vals=[]
        for r in range(3):
            G,z,h=mark(r,func)
            print(label,"mark power",r,"value",h)
            vals.append((z,h))
        if func==mnu:
            assert vals[1][1]<Q(56,1000)
            assert vals[0][1]>Q(57,1000)
            # If nu<=.062, the cost marking (u-1)^2 gives a nonpositive result.
            g=sum(a*z*(h-Q(62,1000)) for a,(z,h) in zip((1,-2,1),vals))
            assert g>0
            print("lower band violation",g)
            # If nu>=.062, marking by u requires a nonnegative result.
            assert vals[1][1]<Q(62,1000)
            print("upper band violation",Q(62,1000)-vals[1][1])
    print("PASS")
if __name__=="__main__":
    S=Space()
    for tag in "pf":check(tag,S)
