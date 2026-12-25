"""Integer certificate. Python 3, no third-party packages."""
from itertools import combinations
from collections import Counter

def partitions(n, start=1, odd=False):
    if n == 0:
        yield ()
        return
    for i in range(start, n+1, 2 if odd else 1):
        if i*2 > n and i != n:
            continue
        for tail in partitions(n-i, i if odd else i+1, odd):
            yield (i,)+tail

def products(v):
    return (a*b*c for a,b,c in combinations(v,3))

def small(n):
    # All rows of length 3, including inputs with multiplicity.
    singles={a*b*(n-a-b) for a in range(1,n//3+1)
             for b in range(a,(n-a)//2+1)}
    upper=len(singles)
    for v in partitions(n):
        if len(v)<4:
            continue
        seen=set()
        if all(z not in seen and not seen.add(z) for z in products(v)):
            upper+=1
    if q[n-2] >= upper:
        return upper,q[n-2],'two ones'
    # Count odd images grouped by length to limit memory.
    by_len={}
    for v in partitions(n,odd=True):
        if len(v)>=3:
            by_len.setdefault(len(v),set()).add(tuple(sorted(Counter(products(v)).items())))
    return upper,sum(map(len,by_len.values())),'odd images'

M=12
R=4096
S=M*(M+1)//2
N=R+S
q=[1]+[0]*N
bad=[0]*(N+1)
for k in range(4,M+1):
    for v in combinations(range(1,M+1),k):
        if len({a*b for a,b in combinations(v,2)})<k*(k-1)//2:
            bad[sum(v)]+=1
B=sum(bad)
assert B==1756
low=bad.copy()
for j in range(1,N+1):
    for i in range(N,j-1,-1):
        q[i]+=q[i-j]
        if j>M:
            bad[i]+=bad[i-j]
assert 50*q[R+1] <= 51*q[R]
assert B*50**S*51**2 > (2**M)*(51**2-50**2)*51**S
print("low subsets",B,"ratio",q[R+1],"/",q[R])
for n in range(75,N+1):
    assert q[n-2] >= q[n]-bad[n]+low[n],n
print("coefficient test passed",75,N)
for n in range(21,75):
    upper,lower,kind=small(n)
    print(n,upper,lower,kind,flush=True)
    assert lower>=upper,n
print("PASS")
