from itertools import permutations, combinations

ps=list(permutations(range(3)))
compose=lambda p,q:tuple(p[q[i]] for i in range(3))
cycle=(1,2,0)
central=[p for p in ps if compose(p,cycle)==compose(cycle,p)]
assert len(central)==3
assert all(sum(p[i]==i for p in central)==1 for i in range(3))
assert all(sum(p[i]==i and p[j]==j for p in ps)==1 for i,j in combinations(range(3),2))
checks=0
for p in ps:
 for i,j in combinations(range(3),2):
  for k,l in combinations(range(3),2):
   assert (int(p[i]==k)+int(p[j]==l)-int(p[i]==l)-int(p[j]==k))!=0
   checks+=1
assert checks==54
print("54 exact checkerboard tests and triple centralizer pin checks passed")
