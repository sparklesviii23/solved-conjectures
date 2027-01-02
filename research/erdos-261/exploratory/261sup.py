def test(K,T):
 S=1
 for i in range(1,T+1):
  N=2<<i
  # double previous powers mod N
  D=0
  b=S
  while b:
   v=b&-b
   D|=v*v
   b-=v
  x=(K+i)%N
  S=D|((D<<x)&((1<<N)-1))|D>>(N-x)
  if S>> (N//2)== S&((1<<(N//2))-1):return i
for k in range(2,70,2):
 print(k,test(k,13))
