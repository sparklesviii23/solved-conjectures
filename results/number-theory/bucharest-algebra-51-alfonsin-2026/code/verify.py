# Replay: python3 -I verify.py  -- independent check of the counterexample to Question 6.1 of arXiv:2611.39094
import itertools
from collections import Counter
M1=[(0,1,2),(0,1,3),(0,1,4),(0,1,5),(0,2,3),(0,2,4),(0,3,5),(0,4,5),(1,2,3),(1,2,4),(1,3,5),(1,4,5)]
M2=[(0,1,2),(0,1,3),(0,1,4),(0,1,5),(0,2,3),(0,2,4),(0,2,5),(1,2,3),(1,3,4),(1,3,5),(2,3,4),(2,3,5)]
def check(B):
    B=[frozenset(b) for b in B]; S=set(B)
    ok=all(any((b1-{x})|{y} in S for y in b2-b1) for b1 in B for b2 in B for x in b1-b2)
    E=range(6); r=3
    rank=lambda X: max(len(b&X) for b in B)
    conn=all(rank(frozenset(X))+rank(frozenset(E)-frozenset(X))>r for k in range(1,6) for X in itertools.combinations(E,k))
    nonb=[frozenset(c) for c in itertools.combinations(E,3) if frozenset(c) not in S]
    # invariant: rank of each 4-set, sorted; and number of rank-2 lines (maximal sets of rank 2 with >=3 elements)
    lines=set()
    for c in nonb:
        L=frozenset(x for x in E if rank(c|{x})==2)
        lines.add(L)
    loops=[x for x in E if rank(frozenset([x]))==0]
    par=[p for p in itertools.combinations(E,2) if rank(frozenset(p))==1]
    def delta(b1,b2):
        ms=Counter(b1)+Counter(b2)
        return sum(1 for a,c in itertools.combinations_with_replacement(range(len(B)),2) if Counter(B[a])+Counter(B[c])==ms)
    prof={}
    for b1,b2 in itertools.combinations_with_replacement(B,2):
        prof.setdefault(len(b1-b2),Counter())[delta(b1,b2)]+=1
    return ok,conn,sorted(map(len,lines)),len(loops),len(par),{d:dict(c) for d,c in sorted(prof.items())}
for name,B in (('M1',M1),('M2',M2)):
    ok,conn,lines,lo,pa,prof=check(B)
    print(name,'matroid:',ok,'connected:',conn,'loops',lo,'parallel pairs',pa,'line sizes',lines,'Delta profile by d:',prof)
