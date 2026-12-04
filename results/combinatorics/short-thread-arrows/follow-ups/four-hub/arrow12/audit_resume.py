from itertools import permutations, product, combinations, combinations_with_replacement
from collections import Counter
import sys, subprocess, concurrent.futures, hashlib, os
from pathlib import Path
p=Path(__file__).resolve().parent
old=p.parent/'arrow08'
terminal=[x for x in range(8) if x.bit_count()>=2]
def nm(m):return sum(i+1 for i in range(3) if m&(1<<i))
want={}
for t in product(terminal,range(1,8),range(1,8),terminal):
 for q in product([1,2],repeat=3):
  v=tuple(i for a in zip(t,q+(0,)) for i in a)[:-1]
  if tuple(reversed(v))<v:continue
  want[('P',''.join(map(str,t)),''.join(map(str,q)))]=1+sum(q)+sum(map(nm,t))
for a in range(8):
 for x in combinations(sorted(product(terminal,[1,2])),3):
  (b,c,d),q=zip(*x)
  want[('S',f'{a}{b}{c}{d}',''.join(map(str,q)))]=1+sum(q)+sum(map(nm,[a,b,c,d]))
assert Counter(k[0] for k in want)=={'P':3192,'S':448}
rows={}
def read(f):
 for line in f.read_text().splitlines():
  fam,m,c,n,ok,g,memo=line.split()
  key=(fam,m,c); assert key in want and n==str(want[key]) and ok=='1' and g==str((want[key]-1)%2) and int(memo)>=0,(line,want.get(key))
  assert key not in rows,key
  rows[key]=line
read(old/'all-output.txt')
for f in sorted(p.glob('case_*.log')):read(f)
missing=sorted(want.keys()-rows.keys(),key=lambda k:(want[k],k))
print('BEFORE',len(rows),'pending',len(missing),'size histogram',Counter(want[k] for k in missing),flush=True)
def run(k):
 name=p/('case_'+'_'.join(k)+'.log')
 proc=subprocess.run([str((p/'four').resolve())],input=' '.join(k)+'\n',text=True,stdout=subprocess.PIPE,check=True)
 assert tuple(proc.stdout.split()[:3])==k
 name.write_text(proc.stdout); return name
if sys.argv[1:] and sys.argv[1]=='run':
 with concurrent.futures.ThreadPoolExecutor(max_workers=int(sys.argv[2])) as ex:
  for idx,result in enumerate(concurrent.futures.as_completed(ex.submit(run,k) for k in missing)):
   read(result.result()); print('closed',idx+1,'total',len(rows),flush=True)
if len(rows)==len(want):
 out=''.join(rows[k]+'\n' for k in sorted(rows)); (p/'verified-results.tsv').write_text(out)
 print('ALL',len(rows),Counter(k[0] for k in rows),'over22',Counter(k[0] for k in rows if want[k]>22),'sha256',hashlib.sha256(out.encode()).hexdigest(),flush=True)
