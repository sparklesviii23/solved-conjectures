import os,subprocess,sys
from collections import Counter
if len(sys.argv)<2: raise SystemExit('usage: audit.py evidence_file [more...]')
root=os.path.dirname(__file__)
exp=set(subprocess.check_output([sys.executable,os.path.join(root,'makecases.py'),'1','31'],text=True).splitlines())
seen=set(); wrong=[]; counts=Counter()
for file in sys.argv[1:]:
 for line in open(file):
  f,m,s,n,ok,val,cache=line.split(); k=' '.join((f,m,s));assert k not in seen;seen.add(k)
  assert len(m)==4 and len(s)==3
  n1=1+sum(map(int,s))+sum(sum(j for j in (1,2,3)if int(i)&1<<(j-1))for i in m)
  assert int(n)==n1
  if int(ok)!=1 or int(val)!=((n1-1)%2):wrong.append(line)
  counts[f]+=1
print('completed',len(seen),'of',len(exp),'; paths,stars',counts,'; wrong',wrong,'; missing',len(exp-seen))
assert not wrong and not (seen-exp)
sys.exit(int(seen!=exp))
