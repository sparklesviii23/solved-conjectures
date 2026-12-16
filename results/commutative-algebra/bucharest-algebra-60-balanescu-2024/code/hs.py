import random, sys
from math import comb
def hdepth(h,DM=60):
    best=0
    for d in range(1,DM+1):
        H=[h(j) for j in range(d+1)]
        if any(x<0 for x in H): break
        c=[0]*(d+1)
        for j in range(d+1):
            for i in range(d-j+1): c[j+i]+=H[j]*(-1)**i*comb(d-j,i)
        if all(x>=0 for x in c): best=d
    return best
n=int(sys.argv[1]); random.seed(int(sys.argv[2])); top=(0,None)
for t in range(int(sys.argv[3])):
    R=10**random.randint(1,4)
    a=[random.randint(1,R)]+[random.randint(-R,R) for _ in range(n)]
    if a[n]<=0: a[n]=-a[n] or 1
    h=lambda j,a=a: sum(a[i]*j**i for i in range(n+1))
    if any(h(j)<0 for j in range(200)): continue
    d=hdepth(h)
    if d>top[0]: top=(d,a); print('hdepth',d,'coeffs a0..an',a,flush=True)
