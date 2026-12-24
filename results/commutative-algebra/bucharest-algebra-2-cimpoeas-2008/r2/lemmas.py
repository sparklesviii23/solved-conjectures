# sanity checks of Lemmas 1, 2, 4 (all subsets, not only hitting sets), small r
from itertools import combinations
def U(A,r,j):
    out=set()
    for p in range(r):
        s=0; ok=True
        for m in range(1,r+1):
            q=(p-m+1)%r; s+= j if q in A else -1
            if s>=0: ok=False;break
        if ok: out.add(p)
    return out
bad=0; tests=0
for (w,j) in [(3,1),(4,1),(3,2),(4,2),(5,1),(3,3),(4,3)]:
    r=(j+1)*w+1
    for s in range(0,w+1):
        for A in combinations(range(r),s):
            A=set(A); u=U(A,r,j); tests+=1
            if len(u)!=(j+1)*(w-s)+1: bad+=1
            if s<w:  # Lemma 2 for one-point extensions B=A+x, x arbitrary
                for x in range(r):
                    if x in A: continue
                    B=A|{x}
                    if not U(B,r,j)<= (u-B): bad+=1
    # Lemma 4
    seen={}
    for X in combinations(range(r),w):
        X=frozenset(X); u=U(set(X),r,j); assert len(u)==1
        G=X|u
        if G in seen: bad+=1
        seen[G]=X
    print('w',w,'j',j,'r',r,'ok so far' if bad==0 else 'BAD',flush=True)
print('tests',tests,'violations',bad)
