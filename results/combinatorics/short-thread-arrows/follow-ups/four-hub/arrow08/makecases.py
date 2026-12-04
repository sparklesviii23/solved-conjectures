from itertools import product,combinations
import sys
A=(3,5,6,7)
w=[sum(i+1 for i in range(3) if j>>i&1) for j in range(8)]
cases=[]
for a,b,c,d, i,j,k in product(A,range(1,8),range(1,8),A,(1,2),(1,2),(1,2)):
 v=(a,i,b,j,c,k,d)
 if v>v[::-1]:continue
 n=1+i+j+k+sum(w[x] for x in (a,b,c,d))
 cases.append((n,'P',f'{a}{b}{c}{d}',f'{i}{j}{k}'))
for triple in combinations(product(A,(1,2)),3):
 for h in range(8):
  n=1+w[h]+sum(w[x]+j for x,j in triple)
  cases.append((n,'S',str(h)+''.join(str(x) for x,j in triple),''.join(str(j) for x,j in triple)))
lo,hi=map(int,sys.argv[1:3])
for n,typ,m,c in sorted(cases):
 if lo<=n<=hi and (len(sys.argv)==3 or typ==sys.argv[3]):print(typ,m,c)
