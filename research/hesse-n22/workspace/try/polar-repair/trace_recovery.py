"""Exact optimization of the guaranteed binary recovery over trace ratios and masses."""
from fractions import Fraction as Q

def prove_cubic(fn,lo,hi):
    if lo==hi:
        assert fn(lo)>0
        return 1
    a=fn(lo);d=fn(hi);p=27*fn((2*lo+hi)/3)-8*a-d
    r=27*fn((lo+2*hi)/3)-a-8*d
    b=(2*p-r)/18;c=(2*r-p)/18
    def positive(a,b,c,d,depth):
        if min(a,b,c,d)>0:return 1
        assert depth<55 and a>0 and d>0
        u=(a+b)/2;v=(b+c)/2;w=(c+d)/2
        x=(u+v)/2;y=(v+w)/2;m=(x+y)/2
        return positive(a,u,x,m,depth+1)+positive(m,y,w,d,depth+1)
    return positive(a,b,c,d,0)

def check(d):
    w,u,sc,a,b,m,j,v,kstar,zstar={
        3:(Q(74377460209,112500000000),Q('.0004'),9985,-40946496,70214677,Q('.0189'),Q('.09'),Q('.67049720725564'),4,Q('.24569511')),
        4:(Q(28557092642133,51200000000000),Q('.00012'),9994,-32327674,54527537,Q('.0166'),Q('.076'),Q('.56097357054768'),8,Q('.29425589'))
    }[d]
    n=d*d
    h=Q(1,3)+Q(sc,10**12)*(a*(3-Q(3,d))+b*(1-Q(1,n)))
    A=3*(h-m-j-u);B=3*(m+j/d)
    assert min(A,B,u)>0
    def score(t,k,z):
        R=d/(1-t)-(d-1);s=1+(R-1)*z
        p=z/k if k else 0
        q=(1-z)/(n-k) if k<n else 0
        return (w-t+3*u*t*(z*p+(1-z)*q))*s+t*(R*z*p*(A*p+B)+(1-z)*q*(A*q+B))
    leaves=[]
    for k in range(n+1):
        lo=max(Q(0),1-Q(n-k,d));hi=min(Q(1),Q(k,d))
        leaves.append(prove_cubic(lambda z:score(v,k,z),lo,hi))
    ceiling=v+Q(2,10**14)
    assert score(ceiling,kstar,zstar)<0
    assert 0<zstar/kstar<Q(1,d) and 0<(1-zstar)/(n-kstar)<Q(1,d)
    print('Joint binary recovery d=',d,'unrestricted',v,'trace-relaxation ceiling',ceiling,'Bernstein leaves',sum(leaves))
    return v
