"""Check projective amplitude symmetries; the lower bound is an analytic proof."""
from random import Random
Z = [(1,0),(0,1),(-1,0),(0,-1)]
def mul(a,b):
    x,y=a;u,v=b
    return x*u-y*v,x*v+y*u
def conj(a):
    return a[0],-a[1]
def form(x,m,k):
    out=(0,0)
    for j,v in enumerate(x):
        if 0<=j+m<len(x):
            a,b=mul(mul(v,x[j+m]),Z[(k*j)%4])
            out=out[0]+a,out[1]+b
    return out
r=Random(2608);count=0
for n in range(5,21):
    for _ in range(5):
        x=[(r.randrange(1,20),r.randrange(-20,20)) for j in range(n)]
        alt=[((-1)**j*a,(-1)**j*b) for j,(a,b) in enumerate(x)]
        rev=list(map(conj,reversed(x)))
        for m in range(1-n,n):
            for k in range(4):
                a,b=form(x,m,k)
                assert form(alt,m,k)==((-1)**(m%2)*a,(-1)**(m%2)*b)
                assert form(rev,m,k)==mul(Z[(k*(n-1-m))%4],(a,-b))
                count+=1
print(f"{count:,} signed-delay amplitude-equivariance checks pass.")
