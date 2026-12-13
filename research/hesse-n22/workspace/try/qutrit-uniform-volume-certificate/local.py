"""Exact neighborhoods of the two Hesse triple shapes."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from weights import *
f0=F(1,256)
f1=F(1,512)
h=X+Y+Z
r=X**2+Y**2+Z**2
def quad(W,t):
    f=W(X+Q,Y+Q,Z+Q,D+t)
    L=f[(1,0,0,0)];M=f[(0,0,0,1)]
    B=f[(1,1,0,0)]/2;A=f[(2,0,0,0)]-B
    C=f[(1,0,0,1)];U=f[(0,0,0,2)]
    g=f-(L*h+M*D+A*r+B*h**2+C*h*D+U*D**2)
    assert min(map(sum,g))==3
    return L,M,A,B,C,U,g

def zero_shape(W):
    a=f0
    assert a<=F(1,250)
    # D >= -3h/2 - .18 h^2 + .93 V.
    assert (Q-a)*(6*F('.18'))**2>=Q
    assert (Q-a)/2-4*a/9>0
    assert ((Q-a)/2-4*a/9)**2>F('.93')**2*(Q+a)**3
    L,M,A,B,C,U,g=quad(W,0)
    c=g[(1,1,1,0)]/6
    b=g[(2,1,0,0)]-3*c
    d=g[(3,0,0,0)]-c-b
    g-=d*(X**3+Y**3+Z**3)+b*h*r+c*h**3
    assert all(sum(i)>=4 or i[3] for i in g)
    k=F('.022')
    # W <= R r + H h^2 + L h + M D + N |h|
    R=A+abs(d)*a+sum(abs(w)*a**(sum(i)-2)/3 for i,w in g.items() if not i[3])-F('.93')*k
    H=B+F('.18')*k+F('.93')*k/3
    L+=3*k/2
    M+=k+3*abs(C)*a+(U+tu-3)*a+sum(abs(w)*a**(sum(i)-1) for i,w in g.items() if i[3])
    N=3*abs(b)*a*a+9*abs(c)*a*a+max(H,0)*3*a
    assert U+tl>3 and F(3,2)-3*F('.18')*a>=1
    print("zero, sign bounds",*(round(float(z),9) for z in (R,M,N+L,M+N-L)))
    assert max(R,M,N+L,M+N-L)<0

def positive_shape(W):
    a=f1
    L,M,A,B,C,U,g=quad(W,D0)
    n1,n2=Q-a,Q+a
    low,high=D0-a,D0+a
    K1,K2=3*D0/mu,3*D0/ml
    b=L/(9*D0**2);c=M/(9*D0**2)
    assert -mu/(9*D0)<=b<=-ml/(9*D0) and al/(9*D0)<=c<=au/(9*D0)
    # |w1|<=l1 sqrt(E), |w2|<=l2 E.
    # w2 = A2 V + B2 h^2 + C2 hd + U2 d^2
    A2=A/(9*D0**2)
    B2=(A/3+B)/(9*D0**2)
    C2=C/(9*D0**2)-2*b/D0
    U2=U/(9*D0**2)-2*c/D0
    l1=F(7,4)*abs(b)+abs(c)
    l2=max(abs(A2),3*abs(B2)+abs(C2),abs(U2)+abs(C2))
    t3=sum(abs(w)*a**(sum(i)-3) for i,w in g.items())
    # |d|^2 |w1| <= l1 a E
    l3=(t3/9+l1+(2*D0+a)*l2)/low**2
    la=l2+l3*a
    lw=l1+2*a*la
    assert lw<=F(2,5)
    gl,gu=tl/9-2*a*F(2,5),tu/9+2*a*F(2,5)
    assert gl*low>Q and gl>F(1,2) and gu<1
    zl,zu=F('.56'),F('.58')
    assert zl**2<=gl*low and gu*high<=zu**2
    assert 1-zu>n2
    kappa=(1-zu)-3*(1-gl)/2-(2*(1-zl)-2*n1)/12-n2/8-4*a*F(9,8)/3
    assert kappa>F('.144')
    theta_l=tl*(tl-6)/24; theta_u=tu*(tu-6)/24
    # Positive entries bound g0*w1 terms. Signs fixed below.
    assert max(A2,B2,U2,b)<0<min(C2,c)
    ub,c0=-b,tu/9+D0*c
    v=K1*A2+1/(9*kappa)
    j=K1*B2+F(27,4)*b*b+2*(D0*b)**2
    # upper bound the absolute coefficient of hd by triangle inequality
    t=max(K2*C2+ub/theta_l,F(27,2)*ub*c+4*c0*D0*ub)
    f=K1*U2+F(27,4)*c*c-c/theta_u+2*c0**2
    # weighted AM-GM |hd| <= h^2/4 + d^2.
    top=max(v,3*(j+t/4),f+t)
    # errors from w^2, dw, and the squared root residual
    # |g0 d+D w-(g0 d+D0 w1)| <= (D0*la+lw) E.
    rem=K2*l3+F(27,4)*(lw+l1)*la*2+la/theta_l+4*(D0*la+lw)*(2*tu/9+high*lw+D0*l1)
    print("positive, kappa, quadratic, residual, net",*(round(float(z),9) for z in (kappa,top,rem*a,top+rem*a)))
    assert top+rem*a<0
def check(WW):
    for W in WW:
        zero_shape(W)
        positive_shape(W)
if __name__=="__main__":check(list(reconstruct()))
