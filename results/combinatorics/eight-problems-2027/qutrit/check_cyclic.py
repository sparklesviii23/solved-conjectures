"""Exact cells for all balanced cyclic ordinary triples."""
import runpy
import json
from pathlib import Path
from fractions import Fraction as F

HERE = Path(__file__).parent
base = runpy.run_path(str(HERE/'check_family.py'))
I, rt = base['I'], base['rt']
W = F('.83079597293')
A = (1-W)/3
D = 10**11


def positive(a,b,c,f,g,h,u=0,v=0,w=0):
    # Hermitian, upper triangle (f+iu, g+iv, h+iw), diagonal (a,b,c)
    x,y,z = f*f+u*u,g*g+v*v,h*h+w*w
    return (a>0 and a*b>x and
            a*b*c+2*((f*h-u*w)*g+(f*w+u*h)*v) > a*z+b*y+c*x)


def read():
    result = {}
    for line in (HERE/'cyclic.jsonl').read_text().splitlines():
        x,y,*row = json.loads(line)
        x,y = F(x),F(y)
        assert all(type(u) is int for u in row)
        a,b,c,f,g,h,u,v,w,l,m,n,r = row
        q = a+b+c
        assert positive(a,b,c,f,g,h,u,v,w)
        assert positive(q-2*a,q-2*b,q-2*c,-2*f,-2*g,-2*h)
        assert positive(r,r,r,l,m,n)
        t = 1+x*x+y*y
        assert D*(t-1) <= q+2*r
        # The remaining single component C, in units of 1/D.
        diag = [D*(W*k+A*t)-2*j-r for k,j in [(1,a),(x*x,b),(y*y,c)]]
        off = [I(D*W*x+f-l)+rt(3)*u, I(D*W*y+g-m)-rt(3)*v,
               I(D*W*x*y+h-n)+rt(3)*w]
        result[x,y] = diag,off
    return result


def cover(x,y,x1,y1,table,depth=0):
    if y>x1 or x*x+y*y>=F('1.85'):
        return 0
    if x>=F('.71') and x1<=F('.74') and y1<=F('.2'):
        return 0
    shift = D*(W+A)*((x1-x)**2+(y1-y)**2)/4
    for key in [(x,y),(x,y1),(x1,y),(x1,y1)]:
        if key not in table:
            break
        diag,off = table[key]
        if not positive(*(I(d-shift) for d in diag), *off):
            break
    else:
        return 1
    assert depth < 22, (x,y,x1,y1)
    if x1-x>=y1-y:
        m=(x+x1)/2
        return cover(x,y,m,y1,table,depth+1)+cover(m,y,x1,y1,table,depth+1)
    m=(y+y1)/2
    return cover(x,y,x1,m,table,depth+1)+cover(x,m,x1,y1,table,depth+1)


def central(b,c,P,V):
    A = (1-V)/3
    K,L = F(1,10),F(7,10)
    q = b+c
    w = A*(1+b)-P+(A+V-K-L)*c
    p = P+L*c
    r = q-w-p
    y = V+A*(1+q)-q+w
    z = V*b+A*(1+q)-q+p
    if any(not (a > 0) for a in [w,p,r,y,z]):
        return False
    H = V*rt(b)-(rt(p*w)+rt(3*q*r))/2
    l = (rt(w*r)+rt(3*q*p))/2
    m = (rt(p*r)+rt(3*q*w))/2
    den = m-l*H/y
    if not (H>0 and den>0):
        return False
    tau = V*(rt(b)-H/y)/den
    residual = V*(m-l*rt(b))/den
    if not (tau*tau*c<1 and residual*residual<K*y):
        return False
    dw = A+V-K-L
    dr = 1-A-V+K
    dH = -((L*w+p*dw)/rt(p*w)+3*(r+q*dr)/rt(3*q*r))/4
    return (A-1+dw)*z+y*(A-1+L)-2*H*dH>0


def near(l,h,s,t,P,V,depth=0):
    if central(I(l,h),I(s,t),P,V):
        return 1
    assert depth < 26, (l,h,s,t)
    if h-l >= t-s:
        m = (l+h)/2
        return near(l,m,s,t,P,V,depth+1)+near(m,h,s,t,P,V,depth+1)
    m = (t+s)/2
    return near(l,h,s,m,P,V,depth+1)+near(l,h,m,t,P,V,depth+1)


if __name__ == '__main__':
    box = base['isolate']()
    _,P,V = box
    assert V < W and A*F('2.85') > F('.15')
    base['check_lower'](P,V)
    cells = near(F('.71')**2,F('.74')**2,F(0),F('.2')**2,P,V)
    print(cells,'central cells')
    table = read()
    a,b,c = F('.71'),F('.74'),F('.2')
    total = sum(cover(x,y,x1,y1,table)
                for x,x1 in [(F(0),a),(a,b),(b,F(1))]
                for y,y1 in [(F(0),c),(c,F(1))])
    print(len(table),'vertices,',total,'interpolation cells')
