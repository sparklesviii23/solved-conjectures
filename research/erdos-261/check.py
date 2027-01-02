"""Cross-check live states through checkpoint 2048 by direct prefix search."""
def run(n,limit):
 a={n}
 greedy=n
 for k in range(n+1,limit+1):
  a={2*r-k*b for r in a for b in (0,1) if 0<=2*r-k*b<k+2}
  if 0 in a:return None
  greedy=(2*greedy)%k
  assert greedy in a and a<={greedy,k+2-greedy}
 return greedy,int(len(a)==2)
def rows(f):
 for line in open(f):
  k,n,r,b,*_=map(int,line.split())
  if k<=2048: yield (k,n,(r,b))
A=set();B=set()
for e in range(2,12):
 K=2**e
 seen=set();seen2=set()
 for n in range(2,K):
  s=run(n,K)
  if not s or s in seen:continue
  seen.add(s)
  if n<K//2:continue
  A.add((K,n,s))
  if K>1024:continue
  u=run(n,2*K)
  if not u or u in seen2:continue
  seen2.add(u)
  B.add((2*K,n,u))
assert A==set(rows('descent.tsv')) and B==set(rows('survivors.tsv'))
print('checked all direct states at checkpoints through 2048')
