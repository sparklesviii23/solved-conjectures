"""Exact check of the polynomial Hermite remainder, including coincident nodes."""
from fractions import Fraction as Q
import random
rng=random.Random(484)
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c
def rem(a,q):
    a=list(a)
    for i in range(len(a)-1,len(q)-2,-1):
        for j in range(len(q)-1):
            a[i-len(q)+1+j]-=a[i]*q[j]
        a[i]=0
    return a[:len(q)-1]
def ev(a,x):
    return sum(v*x**i for i,v in enumerate(a))
n=0
for d in range(7):
    for trial in range(60):
        q=[Q(1)]
        for _ in range(d+1):
            a=Q(rng.randrange(-2,3),3)
            q=mul(q,[-a,Q(1)])
        p=[Q(rng.randrange(-6,7),7) for _ in range(d+1)]
        h=[Q(rng.randrange(-3,4),5) for _ in range(5)]
        D=mul(q,h)
        for i,v in enumerate(p):D[i]+=v
        assert rem(D,q)==p
        x=Q(rng.randrange(-6,7),7)
        # q(z)-q(x)=(z-x) * K(z).
        K=[sum(q[j]*x**(j-i-1) for j in range(i+1,len(q))) for i in range(len(q)-1)]
        test=mul(K,[-x,Q(1)])
        assert test==[q[0]-ev(q,x)]+q[1:]
        n+=1
print(f'PASS {n} exact coalescent Hermite remainder and divided difference checks')
