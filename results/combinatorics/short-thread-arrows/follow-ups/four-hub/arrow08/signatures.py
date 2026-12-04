from itertools import product,combinations
from collections import Counter
pals=Counter(); pats=Counter(); stars=Counter(); 
A=(3,5,6,7)
w=[sum(i+1 for i in range(3) if j>>i&1) for j in range(8)]
for a,b,c,d, i,j,k in product(A,range(1,8),range(1,8),A,(1,2),(1,2),(1,2)):
 v=(a,i,b,j,c,k,d)
 if v>v[::-1]:continue
 n=1+i+j+k+sum(w[x] for x in (a,b,c,d))
 pats[n]+=1
 if v==v[::-1]:pals[n]+=1
for triple in combinations(product(A,(1,2)),3):
 for h in range(8):
  n=1+w[h]+sum(w[x]+j for x,j in triple)
  stars[n]+=1
print('n,path,palindrome,star')
for n in sorted(set(pats)|set(stars)): print(n,pats[n],pals[n],stars[n],sep=',')
print('counts for n>=23', *[sum(v for k,v in c.items() if k>=23) for c in [pats,pals,stars]],'of',sum(pats.values()),sum(pals.values()),sum(stars.values()))
