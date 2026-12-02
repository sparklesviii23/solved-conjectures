from fractions import Fraction as Q
from math import comb,factorial
n=0
for i in range(1,9):
    t=Q(i,9)
    G=Q(i+7,11)
    for j in range(9,24):
        h=Q(1,j)
        c=(1-h*h)/(1+h*h)  # exact cos(delta), delta=2 atan(h)
        c2=2*c*c-1
        A,D=G*t*t*c2/4,G*t*(1-t)*c
        t0=4*A/(4*A+D);G0=4*A/(t0*t0)
        B=Q(5)
        B0=B+G*(t*t/2+(1-t)**2)-G0*(t0*t0/2+(1-t0)**2)
        assert G0*t0*t0/4==A and G0*t0*(1-t0)==D
        assert B0+G0*(t0*t0/2+(1-t0)**2)==B+G*(t*t/2+(1-t)**2)
        assert t0<t and B0>0
        n+=1
# Exact coefficientwise envelope check for exp(-i*u*arcsin(y)).
J=18
def mul(a,b):
    return [sum(a[k]*b[j-k] for k in range(j+1)) for j in range(J+1)]
asin=[Q(0)]*(J+1)
for j in range((J+1)//2): asin[2*j+1]=Q(comb(2*j,j),4**j*(2*j+1))
U=Q(3,2)
major=[Q(0)]*(J+1)
for u in [Q(-3,2),Q(-5,7),Q(0),Q(4,5),U]:
    re=[Q(0)]*(J+1);im=re.copy();m=re.copy();p=[Q(1)]+re[1:]
    for k in range(J+1):
        for j in range(J+1):
            m[j]+=p[j]*U**k/factorial(k)
            if k%2: im[j]+=p[j]*u**k*(-1)**((k+1)//2)/factorial(k)
            else: re[j]+=p[j]*u**k*(-1)**(k//2)/factorial(k)
        p=mul(p,asin)
    assert all(abs(a)+abs(b)<=c for a,b,c in zip(re,im,m))
print(f'PASS {n} exact averaged-curve aliases and 95 exact modulation coefficient checks')
