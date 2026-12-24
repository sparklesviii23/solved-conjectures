# Same scan as scan3.py but over F_5 (q=5), to see whether class counts grow with q.
import sys, itertools, time
q=5; sys.argv=[sys.argv[0],'5','3']
exec(open(sys.argv[0].replace('scan3b.py','bo.py')).read().split('if __name__')[0])
z=(0,)*3; E=[(1,0,0),(0,1,0),(0,0,1)]
pairs=[(0,0),(0,1),(0,2),(1,1),(1,2),(2,2)]
seen=set(); hist={}
for choice in itertools.product([None,0,1,2],repeat=6):
    T=[[z]*3 for _ in range(3)]
    for (i,j),c in zip(pairs,choice):
        v=z if c is None else E[c]; T[i][j]=v; T[j][i]=v
    if all(c is None for c in choice) or not is4(T): continue
    k=min(tuple(tuple(tuple(T[p[i]][p[j]][p[t]] for t in range(3)) for j in range(3)) for i in range(3)) for p in itertools.permutations(range(3)))
    if k in seen: continue
    seen.add(k); t0=time.time()
    nb,nc=classes(T)
    hist[(nb,nc)]=hist.get((nb,nc),0)+1
    print(choice,"|BO|=%d classes=%d (%.0fs)"%(nb,nc,time.time()-t0),"VIOLATION" if nc==0 or nc>4 else "",flush=True)
print("histogram",sorted(hist.items()))
