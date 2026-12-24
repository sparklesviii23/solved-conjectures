# Generalized bracket weights: points of S weigh +a, others -b.
# U(S) = {p : every cyclic interval ending at p (length 1..n) has negative S-weight}.
# Test, for q=4 tight cases: |U(A)| for A in R_{d+2}; bracket parents of X in R_{d+3}.
import sys, itertools
from collections import Counter
d=int(sys.argv[1]); q=int(sys.argv[2]); a=int(sys.argv[3]); b=int(sys.argv[4])
n=d+q*(d+1); k=d+q
def unmatchedL(Fm, Sm):
    L=0; res=0
    for t in range(2*n):
        p=t%n; bb=1<<p
        if Fm&bb: L+=q
        elif not (Sm&bb):
            if L>0: L-=1
            elif t>=n: res|=bb
    return res
def subsets(m,r):
    bits=[i for i in range(n) if m>>i&1]
    for c in itertools.combinations(bits,r):
        yield sum(1<<i for i in c)
L1=set()
for Fm in subsets((1<<n)-1,d):
    Y=unmatchedL(Fm,Fm)
    for r in range(q+1):
        for J in subsets(Y,r): L1.add(Fm|J)
def U(S):
    # p in U iff max over intervals ending at p of weight < 0. Lindley: M_p = w_p + max(0, M_{p-1}); intervals of length<=n.
    w=[a if S>>i&1 else -b for i in range(n)]
    res=0
    for p in range(n):
        s=0; ok=True
        for l in range(n):
            s+=w[(p-l)%n]
            if s>=0: ok=False; break
        if ok: res|=1<<p
    return res
def popc(x): return bin(x).count('1')
s=d+2
RA=[A for A in subsets((1<<n)-1,s) if A not in L1]
RAset=set(RA)
uc=Counter(popc(U(A)) for A in RA)
print("d",d,"q",q,"a,b",a,b,"tau(X)",a*(s+1)-b*(n-s-1),"|R_s|",len(RA),"|U(A)| hist",sorted(uc.items()))
par=Counter(); 
UA={A:U(A) for A in RA}
cnt={}
for A in RA:
    u=UA[A]; 
    for p in range(n):
        if u>>p&1: cnt[A|1<<p]=cnt.get(A|1<<p,0)+1
print("parents hist",sorted(Counter(cnt.values()).items()))
# Theorem-B rule: u_A = each choice; check conflicts with u_A = min element of U(A) etc.
for rule in ("min","max"):
    used=Counter()
    for A in RA:
        u=UA[A]; bits=[p for p in range(n) if u>>p&1]
        uA=bits[0] if rule=="min" else bits[-1]
        X=A|1<<uA; uX=U(X)
        if popc(uX)!=1 or not (uX & u) : print("monotone/raney fail"); break
        used[X]+=1; used[A|uX]+=1
    print(rule,"middle conflicts",sum(1 for v in used.values() if v>1))
