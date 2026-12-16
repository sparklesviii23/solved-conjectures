# Sanity check of the theorem's coverage: for each prime 59<=p<=P, decide whether p is
# represented as a x^2 + c y^2 (x,y>=1) by one of the "good" diagonal forms of forms.py
# (by direct search), and compare with the Legendre-symbol prediction.
import sys
from math import isqrt
P=int(sys.argv[1])
FORMS=[(1,1),(1,4),(1,6),(2,3),(1,10),(2,5),(1,15),(3,5),(1,22),(2,11),(1,58),(2,29),
(1,60),(3,20),(4,15),(5,12),
(1,210),(2,105),(3,70),(5,42),(6,35),(7,30),(10,21),(14,15),
(1,330),(2,165),(3,110),(5,66),(6,55),(10,33),(11,30),(15,22),
(1,462),(2,231),(3,154),(6,77),(7,66),(11,42),(14,33),(21,22)]
DS=[1,6,10,15,22,58,210,330,462]
sieve=bytearray([1])*(P+1); sieve[0]=sieve[1]=0
for i in range(2,isqrt(P)+1):
    if sieve[i]: sieve[i*i::i]=bytearray(len(sieve[i*i::i]))
def leg(a,p):
    r=pow(a%p,(p-1)//2,p); return -1 if r==p-1 else r
def rep(p,a,c):
    y=1
    while c*y*y<p:
        r=p-c*y*y
        if r%a==0:
            x=isqrt(r//a)
            if x>=1 and a*x*x==r: return (x,y)
        y+=1
    return None
nres=0;nprime=0;mism=0;resid=[]
for p in range(59,P+1):
    if not sieve[p]: continue
    nprime+=1
    pred=any(leg(-d,p)==1 for d in DS if d%p)
    act=any(rep(p,a,c) for a,c in FORMS)
    if pred!=act: mism+=1; print("MISMATCH",p,pred,act)
    if not act: nres+=1; resid.append(p)
print("primes 59..%d: %d, residual (no good diagonal rep): %d (%.4f), mismatches %d"%(P,nprime,nres,nres/nprime,mism))
print("first residual primes:",resid[:20])
