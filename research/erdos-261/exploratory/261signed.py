def solve(K,x,D=100):
 s={x}
 for j in range(K+1,K+D+1):
  s={abs(2*x-j*e) for x in s for e in (-1,0,1) if abs(2*x-j*e)<=j+1}
  if 0 in s:return j-K,len(s)
 return None,len(s)
def group(N,D):
 s=set(range(1,N+2))
 for j in range(N+1,N+D+1):
  pass
for K in [2,3,5,10,31,32,63,64,127,128,255,256,512,1024,2048,8192]:
 print(K,solve(K,2),solve(K,K),solve(K,1))
