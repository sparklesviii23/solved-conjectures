from itertools import product
p=[1]; q=[1]
checks=0
for n in range(10):
 for j in range(n+1):
  a,b=[1],[1]
  for _ in range(j):a,b=a+b,a+[-x for x in b]
  samples={tuple(a),tuple(b),tuple(-x for x in a),tuple(-x for x in b)}
  for w in [p,q]:
   for i in range(0,len(w),len(a)):
    assert tuple(w[i:i+len(a)]) in samples
    checks+=1
 p,q=p+q,p+[-x for x in q]
for K in [4,8,13]:
 for rs in product(range(-4,5),repeat=4):
  sums=[0]
  for h in rs:sums.append(sums[-1]+h)
  starts=[i for i in range(K) if all(0<=i+a<K for a in sums)]
  assert starts==list(range(max(0,-min(sums)),min(K,K-max(sums))))
  checks+=1
print(f"{checks} exact dyadic signs and truncated-shift identities")
