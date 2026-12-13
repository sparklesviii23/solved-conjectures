"""Fraction intervals for a mass versus spectral-bias tradeoff."""
from fractions import Fraction as Q
from math import isqrt
if not __debug__:raise RuntimeError('Assertions required')
def root(x):return Q(isqrt(int(10**24*x)),10**12)
h=Q(1,2)
def run(U,eta):
    ell=Q(95,1000)
    L=(root(h)+root(h-ell)+root(ell))**2/3
    T=1-(1-(1-U)*L)**2/2
    B=h-root((T-h)/2)
    assert h+2*(h-B)**2<=T
    assert T+(1-T)*(ell/(1-ell))**2<=1-U**2/2
    assert U<=Q(9391,10000) and 0<eta<Q(1,3)
    def lower(l,r,u,v):
        # b in [l,r], g in [u,v]
        u=max(u,2*((h-r)**2-r*(1-l)))
        v=min(v,2*(h-l)**2)
        if v<u:return 1
        ac=max(0,(h-r)**2-v/2)
        c=ac/(1-l)
        for _ in range(3):
            if c>r:return 1
            c=ac/(1-l-c)
        if c>r:return 1
        if (h+3*u)*u>3*eta*(h+v-l)*(h+v-c):return 1
        D=l*ac
        if D<=0:return -1
        k=Q(27,2)+3*u/(r*((h-l)**2-u/2)) if u<2*(h-l)**2 else Q(27,2)
        return Q(7,4)-7*v/2-(1+6*v)/(8*k)+root(12*(1-U)*6*D*64/42)-9*U*U/4
    stack=[(Q(0),B,Q(0),h)]
    count=0;worst=10
    while stack:
        l,r,u,v=stack.pop()
        count+=1
        g=lower(l,r,u,v)
        if g>0:
            worst=min(worst,g);continue
        if count>50000 or max(r-l,v-u)<Q(1,10**7):raise ArithmeticError((U,tuple(float(x) for x in (l,r,u,v,g))))
        if r-l>v-u:
            a=(r+l)/2
            stack.extend([(l,a,u,v),(a,r,u,v)])
        else:
            a=(u+v)/2
            stack.extend([(l,r,u,a),(l,r,a,v)])
    print("PASS",U,"tail",eta,"max fraction",(U-Q(79313,100000))/(1+2*U),"boxes",count,"margin floor 1e-10",int(worst*10**10))
    return (U-Q(79313,100000))/(1+2*U)
if __name__=="__main__":
    last=total=Q(0)
    for u,n in [(935,10),(930,20),(920,40),(910,60),(900,75),(890,85),(880,100),(870,110),(860,120),(850,125),(840,135),(830,140),(820,150),(810,155),(800,160)]:
        mass=Q(n,1000)
        total+=(mass-last)*run(Q(u,1000),mass)
        last=mass
    total+=(Q(1,6)-last)*run(Q(798,1000),Q(1,6))
    assert total>Q(512,100000)
    print("mean fraction lower",total)
