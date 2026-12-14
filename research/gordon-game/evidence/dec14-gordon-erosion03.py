from itertools import combinations
def subsets(S):
 S=tuple(S)
 for i in range(1<<len(S)):yield frozenset(x for j,x in enumerate(S) if i>>j&1)
boards=arcs=skip=0
for L in range(1,11):
 for m in range(L//2+1,L+1):
  for Q0 in subsets(range(m+1,L+1)):
   Q=Q0|{m}
   for P in subsets(range(m+1,L+1)):
    if not P:continue
    cap=min(sum(q<d for q in Q)-sum(e<=d for e in P) for d in P)
    for H in subsets(range(1,L-m+1)):
     if len(H)>cap:continue
     boards+=1
     def walk(i,U,D,E):
      global arcs,skip
      assert i<m
      assert all(i-q<0 or i-q not in U for q in E)
      for d in D:
       j=i+d
       if j not in U:continue
       qbad=set()
       for q in sorted(E,reverse=True):
        if q<d:
         if j-q not in U:
          assert j-q in H
          qbad.add(q);skip+=1
          continue
         assert i<j-q<m
         arcs+=1
         walk(j-q,U-{j,j-q},D-{d},E-{q}-qbad)
         break
       else:raise AssertionError
     walk(0,set(range(1,L+1))-H,P,Q)
print(boards,arcs,skip)
assert (boards,arcs,skip)==(1384,2400,420)
