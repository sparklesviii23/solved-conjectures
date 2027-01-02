def lengths(maxk,maxspan):
 for k in range(2,maxk+1,2):
  states={r:1<<(r%2) for r in range(1,k+2)}
  m=None
  for i in range(1,maxspan+1):
   j=i+k
   W={}
   for r,p in states.items():
    u=2*r
    if u>j:u-=j
    W[u]=W.get(u,0)|p
   states=W
   if set(W.values())=={3}:
    print(k,'len',i,'sz',len(W))
    break
  else:print(k,'over')
lengths(140,2000)
