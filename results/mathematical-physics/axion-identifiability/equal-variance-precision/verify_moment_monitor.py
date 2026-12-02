from fractions import Fraction as Q
pts=(-1,0,1)
masks=(lambda z:0,lambda z:1,lambda z:Q(z+1,2),lambda z:z*z)
checks=0
for i in range(1,14):
 for j in range(1,15-i):
  w=(Q(i,15),Q(j,15),Q(15-i-j,15))
  mu=sum(p*z for p,z in zip(w,pts))
  m2=sum(p*z*z for p,z in zip(w,pts))
  for B,A in [(Q(1,5),Q(5,3)),(Q(11,7),Q(3,10))]:
   dark,full,lin,quad=[B+A*sum(p*M(z) for p,z in zip(w,pts)) for M in masks]
   est=Q(quad-dark,full-dark)-(2*Q(lin-dark,full-dark)-1)**2
   assert est==m2-mu**2
   checks+=1
# Three rates (including dark/full) cannot detect an omitted independent moment.
w=(Q(1,4),Q(1,2),Q(1,4));v=(Q(3,8),Q(1,4),Q(3,8))
assert all(sum(a*M(z) for a,z in zip(w,pts))==sum(a*M(z) for a,z in zip(v,pts)) for M in masks[:3])
assert sum(a*z*z for a,z in zip(w,pts))!=sum(a*z*z for a,z in zip(v,pts))
print(f'{checks} exact monitor inversion checks plus one fixed-mask alias')
