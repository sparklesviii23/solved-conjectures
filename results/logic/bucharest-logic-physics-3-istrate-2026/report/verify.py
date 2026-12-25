"""Check the closed reachability test against every reachable set by graph search."""
from itertools import combinations
from random import Random

def connected(n,edges):
    seen=1
    while True:
        old=seen
        for e in edges:
            if e&seen:seen|=e
        if seen==old:return seen==(1<<n)-1

def predicted(n,edges):
    C={}
    for i in range(n):
        sig=tuple(bool(e&(1<<i)) for e in edges)
        C[sig]=C.get(sig,0)|(1<<i)
    C=list(C.values())
    small=max((sum(bool(e&c) for c in C) for e in edges),default=0)<=2
    span={0}
    for e in edges:span|={x^e for x in span}
    full=(1<<n)-1
    rank=lambda x:sum(bool(c&x) for c in C)
    ans=[]
    for x in range(full+1):
        cand={x^z for z in span}
        if any((x&c) not in (0,c) for c in C):pass
        elif small:cand={y for y in cand if rank(y)<=rank(x)}
        elif not x:cand={0}
        else:cand.discard(full);cand.add(x)
        ans.append(cand)
    return ans

def check(n,edges):
    if not connected(n,edges):return 0
    pred=predicted(n,edges)
    # Explore each source independently. Skip sources already known in the same SCC.
    done=set()
    for x,target in enumerate(pred):
        if x in done:continue
        queue=[x]; seen={x}
        for z in queue:
            for e in edges:
                if e&z and (e^z) not in seen:
                    seen.add(e^z);queue.append(e^z)
        assert seen==target,(n,edges,x,seen-target,target-seen)
        # Reverse search by complement duality
        queue=[x]; back={x}; full=(1<<n)-1
        for z in queue:
            for e in edges:
                if (e&(full^z)) and (e^z) not in back:
                    back.add(e^z);queue.append(e^z)
        for z in seen&back:
            assert pred[z]==seen
            done.add(z)
    return 1

if __name__=="__main__":
    for n in range(1,5):
        cases=0
        all_edges=list(range(1,1<<n))
        for r in range(len(all_edges)+1):
            for E in combinations(all_edges,r):
                cases+=check(n,E)
        print("all connected simple hypergraphs",n,cases)
    rng=Random(459)
    for n in range(5,10):
        cases=0
        for i in range(1000):
            if i%3==0:
                E=rng.sample(range(1,1<<n),rng.randint(2,n+2))
            elif i%3==1:
                E=[rng.randrange(1,1<<(n-2)) for _ in range(n)]+[(1<<n)-1]
            else:
                C=[1<<j for j in range(n)]
                while len(C)>3 and rng.random()<.8:
                    p=C.pop(rng.randrange(len(C)))
                    C[rng.randrange(len(C))]|=p
                E=[C[j]|C[j+1] for j in range(len(C)-1)]
                for c in C:
                    if rng.random()<.3:E.append(c&rng.randrange(1,1<<n))
            cases+=check(n,sorted(set(E)-{0}))
        print("sampled connected simple hypergraphs",n,cases)
