# f1general.py N : general 8-parameter F1 shape (alpha1 <= a, beta2 <= b), gcd 1, gens <= N:
# check with check4 that H is 4-generated, type 2, Betti (1,4,5,2), not AS, and
# NG <=> alpha1 = beta2 = 1 and min(alpha3,beta3) = min(alpha4,beta4) = 1  (Theorem 1).
import sys, subprocess, collections
from math import gcd
from functools import reduce
N=int(sys.argv[1]); rows=[]
for al3 in range(1,N):
 for be3 in range(1,N):
  for al4 in range(1,N):
   for be4 in range(1,N):
    gp=al3*al4+al3*be4+be3*be4
    if 2*gp>N: break
    for a in range(2,N//gp+1):
     for b in range(2,N//gp+1):
      for al1 in range(1,a+1):
       if b*al1*al4>N: break
       for be2 in range(1,b+1):
        n=(b*gp,a*gp,b*al1*al4+a*be2*(al4+be4),b*al1*(al3+be3)+a*be2*be3)
        if max(n)>N: break
        if reduce(gcd,n)!=1: continue
        rows.append((n,al1==1 and be2==1 and min(al3,be3)==1 and min(al4,be4)==1))
out=subprocess.run(['./check4'],input='\n'.join(' '.join(map(str,n)) for n,_ in rows)+'\n',capture_output=True,text=True).stdout.split('\n')
c=collections.Counter()
for (n,pred),line in zip(rows,out):
    tag=line.split('|')[1].split()
    c[(pred,' '.join(tag[:4]) if tag[0]=='e=4' else tag[0])]+=1
for k,v in sorted(c.items()): print(v,'predicted NG' if k[0] else 'predicted not NG','->',k[1])
