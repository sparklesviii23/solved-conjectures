"""Exact evaluations of necessary frame identities at the two recovered functionals."""
from fractions import Fraction as Q
import auditcone as ac
from faces import freeze,sections
import design
from moments import m,fit,term
import sys
def measures(tag):
    L,y=ac.get(tag)
    return {j:{freeze(k):Q(v,L) for k,v in zip(d['keys'],y[s])} for j,d,s in sections(tag)}
def cost(d,p,H,slot=0):
    return sum(d[3][k]*v for k,v in term(p,H,slot).items())
def extract(d,n,A,select=lambda p:True):
    a,b=design.form(n,A,select)
    return (sum(d[3][k]*v for k,v in a.items())+sum(d[4][k]*v for k,v in b.items()))*84/9**n
def check(tag):
    d=measures(tag)
    print("model",tag)
    def val(e,H):return cost(d,e,H)/6
    print("normalization",val(m.U,m.I))
    for h in range(4):
        t=(h,0,0);u=(h,1,0)
        a=val(u,m.I*(1-m.xx))-Q(6,8)*val(t,m.I)
        b=val(u,m.Y)-Q(3,8)*val(t,m.I)
        print("row",h,a,b,float(a),float(b))
        if h<3:assert a==b==0
    x=design.overlap(1,2);D=design.det(1,2,3)
    nu=extract(d,3,design.square(x))-Q(1,6)
    for k in [1,2,3]:
        h=design.one
        for _ in range(k):h=design.times(h,x)
        v=extract(d,3,h)
        print("Ex^"+str(k),v,float(v))
    collision=extract(d,3,design.one,lambda p:p[1]==p[2])
    print("collision",collision,float(collision))
    print("nu",nu,float(nu))
    print("ED",extract(d,4,D))
    d2=extract(d,4,design.square(D))
    print("ED2",d2,float(d2))
    print("slack inequalities",float(d2-Q(1,12)-5*nu**2),float(nu-Q(9,16)*(collision-Q(1,9))))
if __name__=="__main__":
    for tag in "pf":check(tag)
