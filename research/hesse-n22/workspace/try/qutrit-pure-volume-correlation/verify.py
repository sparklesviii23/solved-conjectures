"""Rational bounds and polynomial identities for the pure-cost estimate."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise ValueError("assertions required")
def root(x):
    assert x>=0
    return Q(isqrt(int(10**24*x)),10**12)
h=Q(1,2)
def diagonal(a,b,s):
    c=1-a-b
    lam=(a,b,c)
    u=(b-c,c-a,a-b)
    f=h-sum(i*i for i in lam)
    D=a*b*c
    E=sum((1 if i==j else 2)*(1-x-y)*(x*y+s*u[i]*u[j])**2 for i,x in enumerate(lam) for j,y in enumerate(lam))
    assert E-2*f*(h-f)==D*(-Q(5,2)+7*f+(1-6*f)*(Q(27,2)*s*s-s))-3*f*(1-6*f)*s*s
    assert (1-2*a+c)*(b-c)**2+(1-2*b+c)*(c-a)**2+2*(a+b)*(a-b)**2==c*(1-3*c)**2+(3-4*c)*(a-b)**2
for i in range(6):
    for j in range(6):
        for k in range(3):diagonal(Q(i,12),Q(j,12),Q(k,3))
print("PASS identities, degree grid 6 x 6 x 3")
def prove(U,B,H,ell,m):
    K=9*U*U/4 if m>5 else Q(2)
    if m==5:assert (U-Q(1,100000))**2<Q(8,9)<U**2
    w=root(12*(1-U))
    t2=1-U*U/2
    T=h+2*(h-B)**2
    L=(root(h)+root(h-ell)+root(ell))**2/3
    assert 0<ell<Q(1,4)<B<H<h and 0<K<=2 and K-2*U*U>0
    assert T+(1-T)*(ell/(1-ell))**2<=t2
    assert T<=1-(1-(1-U)*L)**2/2
    T4=h+2*(h-H)**2
    assert T4<T<t2 and T4<Q(9,16)
    assert h>B>Q(1,6)
    dmin=min(Q(1,8)*Q(3,8)**2,B*(h-B)**2)-B*(h-H)**2
    assert dmin>0
    assert T4+(1-T4)*Q(22,78)**2<T
    assert 6*w*dmin>Q(3,2)*(T4-h)+4*Q(9,100)*(Q(9,100)**2+3*Q(3,100)**2)
    assert w>0
    upper=K*(m-1)/(3*m)-h
    assert 0<upper<Q(1,6)
    count=0;worst=10
    q=Q((m-1)*(m-2),m*m)
    def lower(l,r,u,v):
        # box for b,f. Impose sparse restrictions on f.
        if l>=B:
            d=h-r
            u=max(u,d*(1-2*B+3*B*d/2)/(1-B))
        if v<u:return 10
        D=r*(h-r)**2+l*u/2
        k=Q(27,2)-3*v/D
        if k<=0:return -10
        return Q(7,4)+7*u/2-(1-6*u)/(8*k)+w*root(6*D/q)-K
    stack=[(Q(1,6),B,Q(0),upper),(B,H,Q(0),upper)]
    while stack:
        l,r,u,v=stack.pop()
        count+=1
        g=lower(l,r,u,v)
        if g>0:
            worst=min(worst,g)
            continue
        if count>100000 or max(r-l,v-u)<Q(1,10**7):raise ArithmeticError((U,tuple(float(x) for x in (l,r,u,v,g))))
        if r-l>v-u:
            a=(r+l)/2
            stack.extend([(l,a,u,v),(a,r,u,v)])
        else:
            a=(u+v)/2
            stack.extend([(l,r,u,a),(l,r,a,v)])
    low=U if m>5 else Q(94280,100000)
    print("PASS",m,"U",U if m>5 else "sqrt(8/9)","boxes",count,"margin floor units 1e-10",int(worst*10**10),"mixed lower at .79313",(low-Q(79313,100000))/(1+2*low))
if __name__=="__main__":
    for m,u,b in [(5,94281,3410),(6,9419,3398),(7,9403,3376),(8,9391,3360)]:
        prove(Q(u,100000 if m==5 else 10000),Q(b,10000),Q(43,100),Q(95,1000),m)
