"""Direct arithmetic checks of the overlap proof, independent of the block expansion."""
from math import comb
from itertools import product

for p in (3,5,7,11):
    size={3:729,5:625,7:343,11:121}[p]
    digits=list(product(range(p),repeat=2))
    counts={}
    row=[1]*size
    r=0
    while p**(r+1)<=size:
        r+=1
    for i in range(size):
        if i:
            prev=row
            row=[1]
            for j in range(1,size):
                row.append((prev[j-1]+prev[j]+row[-1])%p**3)
        for k in range(1,r+1):
            if i>=p**k: continue
            for e in range(1,4):
                counts[k,e]=counts.get((k,e),0)+sum(x%p**e!=0 for x in row[:p**k])
    c=counts[1,1]
    for k in range(1,r+1):
        assert counts[k,1]==c**k
        if p==3 and k>=2: assert counts[k,2]*64==8**k*(63+6*k)
        if p==5 and k>=2: assert counts[k,2]*9261==21**k*(8683+1696*k)
    print(p,[(k,*(counts[k,e] for e in range(1,4))) for k in range(1,r+1)])
    if p>5: continue
    from functools import lru_cache
    @lru_cache(None)
    def value(w):
        m,n=[sum(d[z]*p**j for j,d in enumerate(w)) for z in range(2)]
        return sum((1<<k)*comb(m,k)*comb(n,k) for k in range(min(m,n)+1))
    for k in range(1,3 if p==3 else 2):
        for w in product(digits,repeat=k):
            for a,b in product(digits,repeat=2):
                det=value((a,)+w+(b,))*value(w)-value((a,)+w)*value(w+(b,))
                assert det%p**(k+1)==0
    print("overlap passed",p)
for p in range(3,401,2):
    if any(p%d==0 for d in range(2,p)): continue
    n=p*((p-1)//2)
    a,b=[sum((1<<k)*comb(m,k)*comb(n,k) for k in range(m+1))%p**2 for m in (p,p+1)]
    assert a%p==b%p==0 and (b-a)%p**2==p
print("valuation-one witnesses through 400 passed")
