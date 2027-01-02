def D(x):return sum(i<<i for i in range(x.bit_length()) if x>>i&1)
def check(k,J):
 state={u:1 for u in range(k+3)}
 max_min=1
 for j in range(k+1,J+1):
  nxt={}
  for r,c in state.items():
   for y in (2*r,2*r-j):
    if 0<=y<=j+2: nxt[y]=nxt.get(y,0)+c
  state=nxt
  m=min(state.values())
  if m>max_min:
   print(k,j,'pop',len(state),'min',m,'zero',state[0],'max',max(state.values()))
   max_min=m
for k in (0,1,2,4,8,16,30,31,32,63,100,1000,5000):
 check(k,200000)
