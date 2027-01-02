"""Nonplanar extension on the critical angular patch."""
from fractions import Fraction as F
import runpy
from pathlib import Path
base=runpy.run_path(str(Path(__file__).with_name('check_family.py')))
I,rt=base['I'],base['rt']
B,P,V=base['isolate']()
R=rt(B)
A=(1-V)/3
D,L=F(-5,2),F('0.088')


def add(a,b):
    return (a[0]+b[0],a[1]+b[1])


def scale(a,x):
    return a[0]*x,a[1]*x


def mul(a,b):
    return a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]


def star(a):
    return a[0],-a[1]


def norm(a):
    return a[0]*a[0]+a[1]*a[1]


def test(h,m,u):
    b=B+3*h
    p=P+F(2,25)*h
    X=rt((A*(1+b)-p)/b)
    Y=rt(p/b)
    Z=rt((b-A*(1+b))/b)
    W=rt(1-X*X)
    phi=(u/rt(1+u*u),1/rt(1+u*u))
    # conjugate all coordinates on the minus side
    j=F(21,4)*m
    v=5*m
    def column(x,y):
        return ((x+j*y)/rt(2+2*j*j),(y+j*x)/rt(2+2*j*j))
    f=column(W,I())
    g=mul(column(X*Y/W,Z/W),((1-v*v)/(1+v*v),2*v/(1+v*v)))
    l=column(-X*Z/W,Y/W)
    r=R+h+m
    t=norm(l)/A-1
    wf=add(scale(f,r),scale(mul(star(phi),g),-1))
    w0f=add(scale(f,r),scale(mul((I(1)/2,-rt(3)/2),g),-1))
    e=(norm(l)-norm(w0f)/(1+r*r))/t
    a=(rt(1-e)+r*rt(e))/rt(1+r*r)
    c=(r*rt(1-e)-rt(e))/rt(1+r*r)
    wb,wd=rt(e*(1+r*r)),-rt((1-e)*(1+r*r))
    tau=I('-2.65')*R/r
    z=add(mul(wf,star(f)),(t*wb*a-r*A*(1+t),I()))
    G=scale(add(mul(phi,z),scale(mul(wf,star(l)),-tau)),1/(t*wb))
    k=norm(G)
    H=I(0,F(1,10**6))
    s=1+D*H
    dt=t*(D+k+(L*L+D*k)*H+D*L*L*H*H)
    def change(a,c,b,d):
        return t*(D*a*b+s*L*(a*d+c*b+L*H*c*d))
    dx=change(a,-c,a,-c)
    flag=(1-2*A)*dt-dx
    dw=change(wb,wd,wb,wd)-A*dt*(1+r*r)
    loss=add(scale(mul(f,star(l)),tau),scale(G,t*s*(a-H*L*c)))
    dv=norm(f)+t*a*a-A*(1+t)+t*s*k-A*dt-2*mul(star(phi),loss)[0]+H*(dx-A*dt)
    od=add((change(wb,wd,a,-c)-r*A*dt,I()),scale(mul(star(phi),G),-t*(D*wb+L*s*wd)))
    return (flag<0 and dw<0 and dv<0 and dw*dv>H*norm(od)
            and r<1 and t>0 and wb>0 and tau>-4 and tau<0)


def cover(x,y,X,Y,u,U,level=0):
    try:
        if test(I(x,X),I(y,Y),I(u,U)):return 1
    except (ValueError,AssertionError):
        pass
    assert level<32,(x,y,X,Y,u,U)
    if U-u>6*max(X-x,Y-y):
        m=(u+U)/2
        return cover(x,y,X,Y,u,m,level+1)+cover(x,y,X,Y,m,U,level+1)
    if X-x>=Y-y:
        m=(x+X)/2
        return cover(x,y,m,Y,u,U,level+1)+cover(m,y,X,Y,u,U,level+1)
    m=(y+Y)/2
    return cover(x,y,X,m,u,U,level+1)+cover(x,m,X,Y,u,U,level+1)


if __name__=='__main__':
    assert F('.6264')**2*(1+F('.57725')**2)>F('.72325')**2
    assert F('.6272')**2*4/3<F('.72425')**2
    assert F('.57736')**2*3>1
    print(cover(F('-.00055'),F('-.0005'),F('.00055'),F('.0005'),F('.57725'),F('.57736')),'lift cells')
