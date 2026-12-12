"""Angular derivative bound. All control coefficients are computed exactly."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
import gain as g
from gain import X,Y,Z,D,WL,WH,F,comb,product
from math import lcm
from collections import defaultdict

def net(p):
    n=p.deg()[:3]+(12,)
    assert p.deg()[3]<=12
    den=lcm(*(c.denominator for c in p.values()))
    a={e:int(den*c) for e,c in p.items()}
    for axis,m in enumerate(n):
        scale=2 if axis<3 else 1
        table=[comb(m,i)*scale**i for i in range(m+1)]
        factor=lcm(*table)
        b=defaultdict(int)
        for e,v in a.items():
            i=e[axis]
            for j in range(i,m+1):
                b[e[:axis]+(j,)+e[axis+1:]]+=v*(factor//table[i])*comb(j,i)
        den*=factor
        a=b
    return n,den,a

def derivative(w):
    s,t,u=[w.grad(i) for i in (1,2,3)]
    return 4*(s*s*Y+t*t*Z+s*t*(D+X+Y+Z-1)+u*u*(1-X)*D-(s*Y+t*Z+u*D)**2)

def ordered(p,order):
    # y0 >= y1 >= y2 via half-unit variables r,s,t; y0=r, y1=2rs, y2=4rst.
    b=defaultdict(int)
    for e,c in p.items():
        i,j,k=(e[h] for h in order)
        l=e[3]
        for a,b1 in product(range(l+1),repeat=2):
            b[i+j+k+a+b1,j+k+b1,k,l]+=c*comb(l,a)*comb(l,b1)*(-1)**(a+b1)*2**(j+b1+2*k)
    return g.Poly(b)

def sharp(w):
    p=derivative(w)
    for order in [(0,1,2),(1,0,2),(1,2,0)]:
        q=ordered(p,order)
        n,m,b=net(q)
        high=max(b.values())
        assert high<=197*m and len(b)==(n[0]+1)*(n[1]+1)*(n[2]+1)*(n[3]+1)
        # Re-evaluate the ordered substitution and the control net at a rational point.
        r,s,t,u=F(3,8),F(2,7),F(1,5),F(4,5)
        v=[0,0,0]
        v[order[0]],v[order[1]],v[order[2]]=r,2*r*s,4*r*s*t
        expect=p.at(*v,(1-r)*(1-2*r*s)*u)
        assert expect==q.at(r,s,t,u)
        z=[[comb(a,i)*x**i*(1-x)**(a-i) for i in range(a+1)] for a,x in zip(n,(2*r,2*s,2*t,u))]
        den=[lcm(*(y.denominator for y in row)) for row in z]
        z=[[int(y*d) for y in row] for row,d in zip(z,den)]
        actual=sum(c*z[0][i]*z[1][j]*z[2][k]*z[3][l] for (i,j,k,l),c in b.items())
        assert actual==expect*m*den[0]*den[1]*den[2]*den[3]
        print("order",order,"degrees",n,"control count",len(b),"ceiling of max",(high+m-1)//m)
if __name__=="__main__":
    assert g.TL>F(225,29)
    assert 4*g.TL/9*(1-g.TL/9)<F(12,25)
    assert F(141,10)**2>197
    assert F(251,1000)*F(4,10**14)>F(3,5)*F(141,10)*F(8,9)*F(1,10**15)
    for w in (WL,WH):
        assert w.subst(X,Z,Y,D)==w
        sharp(w)
    print("PASS")
