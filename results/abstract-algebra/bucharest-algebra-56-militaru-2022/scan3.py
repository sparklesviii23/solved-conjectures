# n=3 over F_q: scan products with each basis product in {0, e1, e2, e3}; report |BO|/≈ histogram and violations of Question 3.
import sys, itertools
q=int(sys.argv[1]); sys.argv=[sys.argv[0],str(q),'3']
exec(open(sys.argv[0].replace('scan3.py','bo.py')).read().split('if __name__')[0])
z=(0,)*3; E=[(1,0,0),(0,1,0),(0,0,1)]
pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
seen={}; hist={}; viol=[]
for choice in itertools.product([None,0,1,2],repeat=6):
    T=[[z]*3 for _ in range(3)]
    for (i,j),c in zip(pairs,choice):
        v=z if c is None else E[c]; T[i][j]=v; T[j][i]=v
    if all(c is None for c in choice) or not is4(T): continue
    # cheap iso-invariant dedupe: canonical form under permutations of basis
    keys=[]
    for p in itertools.permutations(range(3)):
        pi={p[i]:i for i in range(3)}
        S=tuple(tuple(tuple(T[p[i]][p[j]][p[t]] for t in range(3)) for j in range(3)) for i in range(3))
        keys.append(S)
    k=min(keys)
    if k in seen: continue
    nb,nc=classes(T); seen[k]=(nb,nc)
    hist[(nb,nc)]=hist.get((nb,nc),0)+1
    if nc==0 or nc>4: viol.append((choice,nb,nc)); print("VIOLATION",choice,nb,nc,flush=True)
print("q=%d distinct (up to basis perm) 4-algebras scanned: %d"%(q,len(seen)))
print("histogram (|BO|,#classes):count",sorted(hist.items()))
print("violations:",viol)
