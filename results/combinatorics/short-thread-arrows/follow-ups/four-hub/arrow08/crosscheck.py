from itertools import chain
import subprocess as s,random as r
def convert(line):
 fam,str_m,c=line.split(); masks=list(map(int,str_m));n=4;edges=[]
 for j in range(1,4):
  p=j-1 if fam=="P" else 0
  if c[j-1]=='2':edges.append((p,n));p=n;n+=1
  edges.append((p,j))
 for j,m in enumerate(masks):
  for l in range(1,4):
   if not m&(1<<(l-1)):continue
   p=j
   for _ in range(l):edges.append((p,n));p=n;n+=1
 d=[0]*n
 for a,b in edges:d[a]+=1;d[b]+=1
 f=sum(1<<j for j,x in enumerate(d)if x==1)
 return ' '.join(map(str,[n,*chain.from_iterable(edges),f,f]))
R=r.Random(82404); sig=[line for k in ['path','star']for line in open('arrow08/'+k+'.in')] 
picked=R.sample(sig,20)
inp='\n'.join(convert(line)for line in picked).encode()
ans=s.check_output(['./arrow08/cross_mex'],input=inp).split()
for line,raw,sg in zip(picked,inp.splitlines(),ans):
 expected=(int(raw.split()[0])-1)%2
 assert expected==int(sg)
 print(line.strip(),'independent-full-mex',int(sg))
