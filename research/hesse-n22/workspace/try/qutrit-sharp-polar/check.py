"""Recheck the determinant moment identities on Gaussian rational frames."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-three-weights'))
from audit3 import frame,padded,dot,C
from fractions import Fraction as F
from itertools import product
if not __debug__: raise RuntimeError("Enable assertions")
def test(f):
    v,p,_,_=f()
    n=len(p)
    assert sum(p)==1 and min(p)>=0 and n<=9
    assert all(dot(x,x).real()==1 for x in v)
    for i,j in product(range(3),repeat=2):
        assert sum(t*x[i]*x[j].conj() for t,x in zip(p,v)).real()==F(i==j,3)
    g=[[dot(a,b) for b in v] for a in v]
    x=[[(a*a.conj()).real() for a in row] for row in g]
    a=sum(p[i]*p[j]*x[i][j]**2 for i,j in product(range(n),repeat=2))
    nu=a-F(1,6)
    d=d2=m1=m2=n3=F(0)
    t3=C(0)
    for i,j,k in product(range(n),repeat=3):
        q=p[i]*p[j]*p[k]
        if q==0:continue
        s=x[i][j]+x[j][k]+x[k][i]
        b=g[i][j]*g[j][k]*g[k][i]
        z=1-s+2*b.a
        assert z>=0
        d+=q*z
        d2+=q*z*z
        m1+=q*z*(s-F(3,4))
        m2+=q*z*(s-F(3,4))**2
        t3+=q*b*b
        n3+=q*x[i][j]*x[j][k]*x[k][i]
    assert 0<=nu<=F(1,6)
    assert d==F(2,9) and m1==-nu and m2<=3*nu
    assert d2==2*(t3.real()+n3)-F(1,18)-nu
    assert d2>=F(1,12)+5*nu**2
    print('positive weights',sum(t>0 for t in p),'nu',nu,'determinant square',d2)
def ortho():
    return [[C(int(i==j)) for j in range(3)] for i in range(3)],[F(1,3)]*3,None,None
def hesse():
    # Coordinates (a,b) stand for a + b*omega, with omega^2+omega+1=0.
    def mul(z,w):
        a,b=z;c,d=w
        return (a*c-b*d,a*d+b*c-b*d)
    def star(z):
        a,b=z
        return a-b,-b
    def ip(v,w):
        t=[mul(star(z),y) for z,y in zip(v,w)]
        return tuple(sum(l) for l in zip(*t))
    v=[]
    for j in range(3):
        for t in [(-1,0),(0,-1),(1,1)]:
            row=[(1,0),t,(0,0)]
            v.append(row[j:]+row[:j])
    g=[[ip(a,b) for b in v] for a in v]
    for i,j in product(range(9),repeat=2):
        assert mul(g[i][j],g[j][i])==(4 if i==j else 1,0)
    cnt={0:0,3:0}
    for i,j,k in product(range(9),repeat=3):
        if len({i,j,k})<3:continue
        a,b=mul(mul(g[i][j],g[j][k]),g[k][i])
        cnt[2+2*a-b]+=1
    assert cnt=={0:72,3:432}
    print('Hesse ordered distinct triples by eight times determinant',cnt)
def cubic(t):return t*(t-6)**2-24
if __name__=='__main__':
    assert cubic(F(31,4))<0<cubic(F(194,25))
    for f in (ortho,padded,frame):test(f)
    hesse()
    print('PASS')
