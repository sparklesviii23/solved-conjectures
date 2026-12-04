"""Small independent brute-force game: retained marked edges, no splitting or parity shortcut."""
import functools,random,subprocess
R=random.Random(85518); queries=[]; wanted=[]
def check(es,i0,o0):
 n=len(es)+1;adj=[[]for _ in range(n)]
 for k,(u,v) in enumerate(es):adj[u].append(k);adj[v].append(k)
 @functools.lru_cache(None)
 def g(mask,ins,outs):
  opts=set()
  for k,(u,v) in enumerate(es):
   if mask>>k&1:continue
   for a,b in [(u,v),(v,u)]:
    if (ins>>a&1 or any((mask>>q&1)==0 and q!=k for q in adj[a])) and (outs>>b&1 or any((mask>>q&1)==0 and q!=k for q in adj[b])):
     opts.add(g(mask|1<<k,ins|1<<b,outs|1<<a))
  return next(j for j in range(len(opts)+1) if j not in opts)
 wanted.append(g(0,i0,o0));queries.append(f"{n} "+' '.join(f'{u} {v}'for u,v in es)+f' {i0} {o0}')
for n in range(2,10):
 for rep in range(36):
  es=[(R.randrange(j),j)for j in range(1,n)]
  d=[0]*n
  for u,v in es:d[u]+=1;d[v]+=1
  t=[R.randrange(int(k==1),4)for k in d]
  check(es,sum(1<<j for j,x in enumerate(t) if x&1),sum(1<<j for j,x in enumerate(t)if x&2))
vals=list(map(int,subprocess.check_output(['./arrow08/driver'],input='\n'.join(queries).encode()).split()))
assert vals==wanted,[(q,x,y)for q,x,y in zip(queries,vals,wanted) if x!=y][:1]
print('all',len(vals),'independent raw-rule status-labelled random trees passed; SG histogram:',{k:vals.count(k)for k in set(vals)})
