def D(n):return sum(i<<i for i in range(n.bit_length()) if n>>i&1)
def order(u):
 i,z=1,2%u
 while z!=1:i,z=i+1,(2*z)%u
 return i
def show(N):
 for u in range(3,N+1,2):
  f=order(u);j=2*u
  for M in range(f,j+u.bit_length()+2,f):
   a=((1<<M)-1)//u
   if a>=1<<j:continue
   if (D(a)+pow(2,j+1,a)-2)%a==0:
    d=a*((1<<j)+1);s=M+2*j
    h=(D(d)+(2<<s)-2)//d
    l=h.bit_length()-1
    print('u,M,f,j,a.bit,s/lf,s-2lf',u,M,f,j,a.bit_length(), round(s/l,3),s-2*l)
show(3600)
