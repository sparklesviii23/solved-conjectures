"""Planar pair interpolation and angle tests. Run with assertions enabled."""
from fractions import Fraction as F
from pathlib import Path
from math import isqrt
import json

if not __debug__:
    raise RuntimeError("Enable assertions")

D = 10**11
W = F('.83079597293')
A = (1-W)/3
Q = F('.658')
bands = [(F(d),F(p)) for d,p in
         [('.5','1.35'),('.55','1.58'),('.60','1.73'),
          ('.70','2'),('.80','2.3'),('.90','2.6')]]


def geom():
    # r_min > .658 follows by binary. The exact family checker supplies V* < W.
    c = F('.3358')
    assert c*c < 2*A
    assert (Q*Q*(1-c*c)+c*c-A*(1+Q*Q))**2 < 4*Q*Q*c*c*(1-c*c)
    # P bounds apply with z at most the right endpoint times two.
    for z,P in [(F('1.10'),F('1.58'))]+[
            (2*(bands[i+1][0] if i<5 else F(1)),bands[i][1]) for i in range(1,6)]:
        assert 1<z<P and 4*(1-1/P)*(P-1) > (1/Q-Q)**2 and 4*(z-1/P)*(P-z) > (1/Q-Q)**2
    P, z, t = F('1.35'),F('1.10'),F('.77')
    assert 4*(1-1/P)*(P-1) > (1/t-t)**2 and 4*(z-1/P)*(P-z) > (1/t-t)**2
    assert (1-F('.55'))/2>F('.474')**2
    assert F('1.58')/F('.92') < F('1.72')


def rootlo(x):
    N=10**14
    return F(isqrt(x*N*N//1),N)


def matrix(row):
    assert len(row)==14 and all(type(v) is int for v in row)
    a,h,o,v,l,g,w,b,j,p,r,f,k,s = row
    if not (a>0 and b>0 and l>0 and f>0 and
            a*h>o*o+v*v and b*j>p*p+r*r and l*g>w*w and f*k>s*s):
        return False
    if not (D>a+h and D>b+j and a+h+b+j>D and D>a+b and
            (D-a-b)*(D-h-j)>(o+p)**2+(v-r)**2):
        return False
    return (D-a-h < A*(D+l+g) and D-b-j < A*(D+f+k) and
            D-a-b-A*D+(1-2*A)*(l+g+f+k)-l-f<0)


def edge(i,x,y,j,k,d):
    # Cubic Bernstein coefficients on an edge, at either phase endpoint.
    for co,si in [(0,1),(rootlo((1-d)/2),rootlo((1+d)/2))]:
        def data(row):
            a,h,o,v,l,g,w = row[7*i:7*i+7]
            t = A*(D+l+g)
            # Round the coefficient down when the multiplier is negative.
            err=F(1,10**14) if si!=1 else F(0)
            return (t-a-l,t-h-g,o*co+v*si+w+err*(min(0,o)+min(0,v)))
        a0,b0,c0 = data(j)
        a1,b1,c1 = data(k)
        def bil(a,b,c,x,y):
            return a*x*y+b+(x+y)*c
        if not (bil(a0,b0,c0,x,x)>0 and bil(a1,b1,c1,y,y)>0 and
                2*bil(a0,b0,c0,x,y)+bil(a1,b1,c1,x,x)>0 and
                2*bil(a1,b1,c1,x,y)+bil(a0,b0,c0,y,y)>0):
            return False
        # The lower chord argument uses nonnegative endpoint values for o cos+v sin.
        for row in (j,k):
            o,v = row[7*i+2:7*i+4]
            if o*co+v*si+F(1,10**14)*(min(0,o)+min(0,v)) < 0:
                return False
    return True


def cover(table,d,P,x,y,X,Y,depth=0):
    if d==F('.474'):
        if x>F('.77') or y>F('1.72') or Y<F('.92'):
            return 0
    else:
        if x>Y or (x*y>P and not (d==F('.5') and x<=F('.92') and x*y<=F('1.58'))):
            return 0
    if (d==F('.5') and min(x,y)>=F('.72325') and max(X,Y)<=F('.72425')):
        return 0
    rows=[table(d,a,b) for a,b in [(x,y),(x,Y),(X,y),(X,Y)]]
    if all(r and matrix(r) for r in rows):
        j,k,l,m=rows
        if (edge(0,x,X,j,l,d) and edge(0,x,X,k,m,d) and
            edge(1,y,Y,j,k,d) and edge(1,y,Y,l,m,d)):
            if hasattr(table,'record'):
                table.record(d,x,y,X,Y,rows)
            return 1
    assert depth<32,(d,x,y,X,Y,rows)
    if X-x>=Y-y:
        z=(x+X)/2
        return cover(table,d,P,x,y,z,Y,depth+1)+cover(table,d,P,z,y,X,Y,depth+1)
    z=(y+Y)/2
    return cover(table,d,P,x,y,X,z,depth+1)+cover(table,d,P,x,z,X,Y,depth+1)


def check(table):
    for d,P in bands+[(F('.474'),None)]:
        cut=[Q,F(4)] if d!=F('.5') else [Q,F('.72325'),F('.72425'),F(4)]
        n=0
        for x,X in zip(cut,cut[1:]):
            for y,Y in zip(cut,cut[1:]):
                n+=cover(table,d,P,x,y,X,Y)
        print(d,n,"rectangles",flush=True)


if __name__=="__main__":
    geom()
    rows={}
    with Path(__file__).with_name('planar.jsonl').open() as f:
        for line in f:
            d,x,y,*row=json.loads(line)
            rows[F(d),F(x),F(y)]=row
    print(len(rows),"planar vertices")
    check(lambda d,x,y:rows.get((d,x,y)))
