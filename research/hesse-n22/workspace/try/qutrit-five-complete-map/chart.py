"""Common qutrit gauge. Each output row is a + phase*b in two real components."""
from fractions import Fraction as F
CENTER=tuple(F(x,100) for x in (33,36,40,43,48,51))
def rows(shape,sqrt):
    l1,l2,l3,l4,x,y=shape
    l5=2-l1-l2-l3-l4
    p=((l1+l2+x)/2,(l1+l2-x)/2)
    q=((l4+l5+y)/2,(l4+l5-y)/2)
    cos=(l3*l3-x*x-y*y)/(2*x*y)
    cw=sqrt((1+cos)/2); sw=sqrt((1-cos)/2)
    # Negative x component for the singleton Bloch vector.
    T=[[sqrt((l3-x-y*cos)/2),-sqrt((l3+x+y*cos)/2)],
       [sqrt(q[0])*cw,sqrt(q[0])*sw],[-sqrt(q[1])*sw,sqrt(q[1])*cw]]
    V=[[-row[k] for row in T] for k in range(2)]
    den=[1+sqrt(t) for t in p]
    V.extend([[int(i==j)-sum(T[i][k]*T[j][k]/den[k] for k in range(2)) for j in range(3)] for i in range(3)])
    z=[0,0,0]
    out=[]
    for i,denom,low,length in [(0,x,p[1],l1),(3,y,q[1],l4)]:
        c=sqrt((length-low)/denom);s=sqrt(1-(length-low)/denom)
        for h,g in [(s,c),(-c,s)]:out.append(([h*t for t in V[i+1]],[g*t for t in V[i]]))
        if i==0:out.append((V[2],z))
    return out
def phases():
    return [(u*((1-t*t)/(1+t*t))-v*(2*t/(1+t*t)),v*((1-t*t)/(1+t*t))+u*(2*t/(1+t*t))) for u,v in [(1,0),(0,1),(-1,0),(0,-1)] for t in [F(0),F(4,15),F(11,19)]]
