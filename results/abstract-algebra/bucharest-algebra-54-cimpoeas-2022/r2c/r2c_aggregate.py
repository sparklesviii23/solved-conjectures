# Usage: python -I r2c_aggregate.py LOG...   Collects C/Q/COUNTEREXAMPLE lines (deduplicated by group id),
# checks that every Q-target is itself a recorded non-monomial group, prints per-order counts and totals.
import sys,collections
C={};Q={};X=[]
for f in sys.argv[1:]:
    for line in open(f):
        w=line.split()
        if not w: continue
        if w[0]=='C': C[(int(w[1]),int(w[2]))]=line.strip()
        elif w[0]=='Q': Q[(int(w[1]),int(w[2]))]=(int(w[3]),int(w[4]))
        elif w[0]=='COUNTEREXAMPLE': X.append(line.strip())
allids=set(C)|set(Q)
missing=[(g,t) for g,t in Q.items() if t not in allids]
per=collections.Counter(n for n,i in allids)
perC=collections.Counter(n for n,i in C)
print('non-monomial groups:',len(allids),'direct (C):',len(C),'inherited (Q):',len(Q),'counterexamples:',len(X))
print('Q-targets not in list:',missing[:10],len(missing))
print('orders with non-monomial groups:',len(per))
print('per order (n:total/direct):',' '.join('%d:%d/%d'%(n,per[n],perC[n]) for n in sorted(per)))
print('direct ids:',' '.join('%d_%d'%g for g in sorted(C)))
for x in X: print(x)
