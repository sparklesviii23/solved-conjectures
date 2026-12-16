# Replay: python3 -I simple3.py N  -- simple rank-3 matroids on N points (linear spaces), Delta-profiles, collisions.
import sys, itertools
from collections import Counter, defaultdict
N=int(sys.argv[1]); P=range(N)
cands=[frozenset(c) for k in range(3,N) for c in itertools.combinations(P,k)]
spaces=[]
def rec(i,chosen):
    if i==len(cands): spaces.append(list(chosen)); return
    rec(i+1,chosen)
    L=cands[i]
    if all(len(L&M)<=1 for M in chosen): rec(i+1,chosen+[L])
rec(0,[])
perms=list(itertools.permutations(P))
def canon(lines):
    return min(tuple(sorted(tuple(sorted(p[x] for x in L)) for L in lines)) for p in perms)
seen=set(); reps=[]
for S in spaces:
    c=canon(S)
    if c not in seen: seen.add(c); reps.append(S)
def bases(lines):
    return [frozenset(t) for t in itertools.combinations(P,3) if not any(set(t)<=L for L in lines)]
def profile(B):
    prof=defaultdict(Counter); idx={b:i for i,b in enumerate(B)}
    for b1,b2 in itertools.combinations_with_replacement(B,2):
        ms=Counter(b1)+Counter(b2)
        cnt=sum(1 for a,c in itertools.combinations_with_replacement(B,2) if Counter(a)+Counter(c)==ms)
        prof[len(b1-b2)][cnt]+=1
    return tuple(sorted((d,tuple(sorted(c.items()))) for d,c in prof.items()))
groups=defaultdict(list)
for S in reps:
    B=bases(S)
    if not B: continue
    groups[profile(B)].append(sorted(map(sorted,S)))
coll=[v for v in groups.values() if len(v)>1]
print('N',N,'simple rank-3 matroids (iso classes):',len(reps),'collisions:',len(coll))
for v in coll[:5]: print('  same profile:',v)
