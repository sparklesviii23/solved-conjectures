def has(k,T):
 # test with dynamic hierarchical conditions
 S={0}
 for i in range(1,T+1):
  N=1<<i
  S={(x*2+a)%(N*2) for x in S for a in (0,k+i)}
  if all((x^N) in S for x in S):return i
for t in range(2,14,2):
 d={}
 for k in range(0,1<<(t+1),2):
  r=has(k,t)
  d[r]=d.get(r,0)+1
 print(t,d)
