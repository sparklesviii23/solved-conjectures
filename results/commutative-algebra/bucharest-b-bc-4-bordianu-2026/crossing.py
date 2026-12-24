# real crossing q*(n): largest real q with max over odd j of D/(A-B) <= 1  (B-BC-4 asymptotics)
import sys, mpmath as mp
mp.mp.dps=40
def lC(a,b): return mp.loggamma(a+1)-mp.loggamma(b+1)-mp.loggamma(a-b+1)
def worst(n,q):
    s=2*n-1-q; best=-mp.inf
    # scan odd j near the maximum: coarse then refine
    J=[j for j in range(1,int(q-n+1)+1,2)]
    def f(j):
        A=lC(s+n+j-2,n-1+j); B=lC(s+j-1,j); D=lC(q-n+1,j)
        return D-A-mp.log(1-mp.e**(B-A))
    lo,hi=0,len(J)-1
    while hi-lo>3:
        m1=lo+(hi-lo)//3; m2=hi-(hi-lo)//3
        if f(J[m1])<f(J[m2]): lo=m1
        else: hi=m2
    return max(f(J[i]) for i in range(max(0,lo-3),min(len(J),hi+4)))
for n in map(int,sys.argv[1:]):
    a,b=mp.mpf(1.80)*n,mp.mpf(1.83)*n
    for _ in range(60):
        c=(a+b)/2
        if worst(n,c)<=0: a=c
        else: b=c
    print(n, mp.nstr(a,15), mp.nstr(a/n,12), flush=True)
