# Replay: python3 -I code/check18.py
# Checks the six identities of Conjecture 18 (arXiv:2409.11268) for k=2,3,4, both readings:
#   set   = multiplicities over distinct image partitions; multi = images counted with multiplicity.
import itertools, math
from collections import Counter
def parts(n, maxp=None):
    if maxp is None: maxp=n
    if n==0: yield (); return
    for a in range(min(n,maxp),0,-1):
        for r in parts(n-a,a): yield (a,)+r
N=34
P=[list(parts(n)) for n in range(N+1)]
def pre(l,k): return tuple(sorted((math.prod(c) for c in itertools.combinations(l,k)),reverse=True))
def mset(S,p): return sum(x.count(p) for x in S)
img={}
for k in (2,3,4):
    for n in range(N+1):
        L=[pre(l,k) for l in P[n] if len(l)>=k]
        img[(k,n,'set')]=set(L); img[(k,n,'multi')]=L
def delta(f,j,n):  # forward difference j times at n
    return sum((-1)**(j-i)*math.comb(j,i)*f(n+i) for i in range(j+1))
for mode in ('multi','set'):
  bad=[]
  for k in (2,3,4):
    for p in (1,2,3,5,7):
        for n in range(0,N-k+1):
            lhs=delta(lambda m: mset(img[(k,m,mode)],p),k-1,n)
            rhs=mset(P[n],p)
            if lhs!=rhs: bad.append((k,p,n,lhs,rhs))
  print(mode,len(bad),bad[:6])

def M(k,mode,p,a,b): return sum(mset(img[(k,m,mode)],p) for m in range(a,b+1))
def MP(p,a,b): return sum(mset(P[m],p) for m in range(a,b+1) if m>=0)
ids = [
 ("m4[n,n+1]", lambda k,mode,n: M(k,mode,4,n,n+1), lambda n: MP(2,n,n)+MP(4,n,n+1)),
 ("m6(n)", lambda k,mode,n: M(k,mode,6,n,n), lambda n: MP(6,n,n)+MP(2,n-2,n-2)-MP(3,n-2,n-2)),
 ("m6[n,n+1]", lambda k,mode,n: M(k,mode,6,n,n+1), lambda n: MP(3,n,n)+MP(6,n,n+1)),
 ("m9[n,n+2]", lambda k,mode,n: M(k,mode,9,n,n+2), lambda n: MP(3,n,n)+MP(9,n,n+2)),
 ("m10[n,n+1]", lambda k,mode,n: M(k,mode,10,n,n+1), lambda n: MP(5,n,n)+MP(10,n,n+1)),
]
for mode in ('multi','set'):
  for name,L,R in ids:
    bad=[]
    for k in (2,3,4):
      for n in range(0,N-k-2):
        lhs=delta(lambda m: L(k,mode,m),k-1,n); rhs=R(n)
        if lhs!=rhs: bad.append((k,n,lhs,rhs))
    print(mode,name,len(bad),bad[:4])
