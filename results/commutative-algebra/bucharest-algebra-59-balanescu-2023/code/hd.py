# hdepth of squarefree module via Bruns-Krattenthaler-Uliczka / Cimpoeas formula
import sys, itertools
from math import comb
def hdepth(alpha):
    n=len(alpha)-1
    best=-1
    for d in range(n+1):
        if all(sum((-1)**(k-j)*comb(d-j,k-j)*alpha[j] for j in range(k+1))>=0 for k in range(d+1)):
            best=d
    return best
def polymul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c
def alpha_I(ns):
    p=[1]
    for n in ns:
        q=[comb(n,k) for k in range(n+1)]; q[0]=0
        p=polymul(p,q)
    return p
if __name__=="__main__":
    maxN=int(sys.argv[1]); bad=0; cnt=0
    for r in range(3,maxN+1):
        for ns in itertools.combinations_with_replacement(range(1,maxN+1),r):
            N=sum(ns)
            if N>maxN: continue
            if sum(1 for x in ns if x%2==0)<2: continue
            cnt+=1
            h=hdepth(alpha_I(ns))
            if h!=(N+r)//2:
                bad+=1; print("MISMATCH",ns,h,(N+r)//2,flush=True)
    print("checked",cnt,"bad",bad)
