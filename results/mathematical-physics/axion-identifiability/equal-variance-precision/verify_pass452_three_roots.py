from fractions import Fraction as Q
S=(Q(3,4),Q(4,5),Q(41,50))
dm,dp,D=Q(28,1000),Q(1,1000),Q(1,100)
def ab(s):
 u,v=s*s,(1-s)**2
 return u,v,dm/u,dp/v
M=[[1/u**2,-1/v**2,b-a,16*D*b] for u,v,a,b in map(ab,S)]
for i in range(3):
 k=next(j for j in range(i,3) if M[j][i])
 M[i],M[k]=M[k],M[i]
 z=M[i][i];M[i]=[x/z for x in M[i]]
 for j in range(3):
  if i!=j:
   z=M[j][i]; M[j]=[x-z*y for x,y in zip(M[j],M[i])]
em,ep,L=(r[3] for r in M)
K=Q(3,4)*D*(L-8*D)
assert min(em,ep)>0
var,cum=[],[]
for s in S:
 u,v,a,b=ab(s)
 G=(a-b)/D
 V=(a/G,b/G); w=(em/(G*u*u),ep/(G*v*v))
 kap=tuple(Q(3,4)*(x-8*z*z) for x,z in zip(w,V))
 raw=tuple(x+3*z*z for x,z in zip(kap,V))
 assert 1<G<4 and min(V)>0
 assert all(z*z<x<z for x,z in zip(raw,V))
 assert (G*V[0]*u,G*V[1]*v,G*w[0]*u*u,G*w[1]*v*v)==(dm,dp,em,ep)
 assert V[0]-V[1]==D and kap[0]-kap[1]==K
 var.append(V);cum.append(kap)
for rows in (var,cum):
 H=[tuple(x+sum(rows[r][0] for r in range(3) if r!=q) for x in row) for q,row in enumerate(rows)]
 assert H[0]==H[1]==H[2]
print("Three exactly matched finite-jet worlds; six strict realizable moment pairs; exact monitor cumulant checks passed")
