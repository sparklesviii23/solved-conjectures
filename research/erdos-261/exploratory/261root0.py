def roots(m,c):
 # x odd, F_c(x)=0
 S=[(1,-c//2)]
 for j in range(1,m):
  S=[(x+(d<<j),(r+d*(j-c))//2) for x,r in S for d in (0,1) if not (r+d*(j-c))%2]
 return S
for c in [0,-2,-4,-6]:
 print('c',c)
 for m in [3,4,5,6,7,8,9,10,12,16,24,32,64,100,200,500,1000,2000,4000]:
  S=roots(m,c)
  print(m,len(S),sorted(set(x%256 for x,_ in S))[:20], [r for x,r in S][:10])
