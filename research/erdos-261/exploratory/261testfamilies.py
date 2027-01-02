def D(n):return sum(i<<i for i in range(n.bit_length()) if n>>i&1)
def example(v,P,M):
 Y=(1<<v)-1;b=Y//P;a=Y*b
 assert (1<<M)%a==1%a
 j=((2<<M)-2)//a
 assert pow(2,j,a)%Y==1%Y
 X=1<<j
 denom=a*(X+1)
 print('v,P,b,a,M,j',v,P,b,a,M,j)
 for L in range(1,2*b+1):
  C=(X**(2*L)-1)//(X+1)
  if ((2<<M)*C+D(a))%a:continue
  s=2*j*L+M
  H,R=divmod((2<<s)+D(denom)-2,denom)
  assert R==0
  n=H-s;q=(1<<s)-denom
  assert n>1 and 0<q<1<<s and H*q-D(q)==n<<s
  print(s,'bits',n.bit_length(),'suffix',n%64,'q',q%64,'equality true')
  break
example(2,1,6)
