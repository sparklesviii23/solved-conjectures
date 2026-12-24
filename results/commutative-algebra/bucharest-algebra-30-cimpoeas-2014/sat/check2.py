# Second, independent checker (set-based, no bitmask array). usage: check2.py N K FILE
# Enumerates independent sets of C_N recursively as frozensets; expands every interval [F,G]; checks exact partition
# (faces of size > K not covered are allowed as singleton intervals).
import sys, itertools
n,k,fn=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
def toset(x): return frozenset(i+1 for i in range(n) if x>>i&1)
def adj(i,j): return (i-j)%n in (1,n-1)
def indset(S): return all(not adj(i,j) for i,j in itertools.combinations(S,2))
faces=set()
def rec(i,cur):
    if i>n:
        faces.add(frozenset(cur)); return
    rec(i+1,cur)
    if (not cur or cur[-1]!=i-1) and not (i==n and cur and cur[0]==1): rec(i+1,cur+[i])
rec(1,[])
seen={}
ok=True
for line in open(fn):
    if not line.strip(): continue
    F,G=map(toset,map(int,line.split()))
    if not F<=G or not indset(G) or len(G)<k or max(G,default=1)>n: ok=False; print("bad interval",sorted(F),sorted(G)); break
    D=sorted(G-F)
    for r in range(len(D)+1):
        for E in itertools.combinations(D,r):
            H=F|frozenset(E); seen[H]=seen.get(H,0)+1
miss=[H for H in faces if H not in seen and len(H)<=k]
dup=[H for H,c in seen.items() if c>1]
extra=[H for H in seen if H not in faces]
ok=ok and not miss and not dup and not extra
print(f"check2 N={n} K={k} faces={len(faces)} missing={len(miss)} dup={len(dup)} nonfaces={len(extra)} => {'VALID' if ok else 'INVALID'}")
