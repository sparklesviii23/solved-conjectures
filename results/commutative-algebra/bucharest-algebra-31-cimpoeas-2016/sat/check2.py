# Checker 2 (independent, set based): python3 -I check2.py n m K file [path]
import sys
n,m,K=map(int,sys.argv[1:4]); path=len(sys.argv)>5
def face(S):  # S: frozenset of vertices 1..n; no m cyclically consecutive (path: no m consecutive in 1..n)
    if path: return not any(all(i+j in S for j in range(m)) for i in range(1,n-m+2))
    return not any(all(((i+j)%n)+1 in S for j in range(m)) for i in range(n))
seen=set(); ok=True; cnt=0
for line in open(sys.argv[4]):
    if line.startswith('#') or not line.strip(): continue
    F,G=map(int,line.split()); cnt+=1
    Fs=frozenset(i+1 for i in range(n) if F>>i&1); Gs=frozenset(i+1 for i in range(n) if G>>i&1)
    if not (Fs<=Gs and face(Gs) and len(Gs)>=K): ok=False; print('bad',F,G); break
    free=sorted(Gs-Fs)
    for t in range(1<<len(free)):
        H=Fs|frozenset(free[i] for i in range(len(free)) if t>>i&1)
        if H in seen: ok=False; print('overlap',sorted(H)); break
        seen.add(H)
    if not ok: break
# all faces: build by DFS over vertices (independent of bitmask rotation code)
if ok:
    def rec(i,S):
        if i>n:
            yield frozenset(S); return
        yield from rec(i+1,S)
        S.append(i)
        if face(frozenset(S)) : yield from rec(i+1,S)
        S.pop()
    nf=0
    for H in rec(1,[]):
        nf+=1
        if H not in seen and len(H)<K: ok=False; print('uncovered',sorted(H)); break
    if ok and any(not face(H) for H in seen): ok=False; print('nonface covered')
print('VALID' if ok else 'INVALID', 'n=%d m=%d K=%d intervals=%d faces=%d'%(n,m,K,cnt,nf if ok else -1))
