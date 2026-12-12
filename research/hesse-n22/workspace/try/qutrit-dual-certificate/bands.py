"""Exact necessary proportionality on individual frames."""
from probe import *
from design import parts,cut,plus,c,one,square,overlap
import collapse,math
def value(d,r,A,select=lambda p:True):
    col=[]
    for p in parts(3):
        if not select(p):continue
        n=max(p)+1
        e=(p.count(0)+r-1,p.count(1),p.count(2))
        den=math.prod(range(7,10-n))
        for y,b in cut(A,p).items():
            col.append((e,0,collapse.convert((-1,-1,y),[0,1,2])*Q(b,den)))
    t=m.writefields(m.fields(col))
    return sum(d[3][k]*v for k,v in t.items())*Q(84,9**3)
def run(tag):
    d=measures(tag)
    x=overlap(1,2)
    print("model",tag)
    for r in range(3):
        s=cost(d,(r,0,0),m.I)/6
        ex=1+value(d,r,plus(x,c(-1,one)))/s
        ex2=1+value(d,r,plus(square(x),c(-1,one)))/s
        nc=value(d,r,one,lambda p:p[1]!=p[2])/s
        print("mark",r,"s",float(s),"Ex",ex,"nu",ex2-Q(1,6),float(ex2-Q(1,6)),"collision",1-nc,float(1-nc))
if __name__=="__main__":
    for tag in "pf":run(tag)
