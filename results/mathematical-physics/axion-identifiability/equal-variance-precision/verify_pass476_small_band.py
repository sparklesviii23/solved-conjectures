from fractions import Fraction as F
def solve(A,b):
 n=len(b); M=[list(map(F,row))+[F(x)] for row,x in zip(A,b)]
 for j in range(n):
  i=next(i for i in range(j,n) if M[i][j]); M[i],M[j]=M[j],M[i]
  d=M[j][j]; M[j]=[x/d for x in M[j]]
  for i in range(n):
   if i!=j:
    d=M[i][j];M[i]=[x-d*y for x,y in zip(M[i],M[j])]
 return [row[-1] for row in M]
def coeff(n,j):
 from math import prod,factorial
 return F((-2)**j*prod(n*n-i*i for i in range(j)),
          factorial(j)*prod(range(1,2*j,2)))
for m in range(12,97,6):
 A=[[coeff(m*i//6,j) for i in range(1,7)] for j in range(6)]
 y=[0,0,0,0,0,m**10]
 u=solve(A,y)
 assert [sum(a*b for a,b in zip(row,u)) for row in A]==y
for L in range(5,15):
 n=2*L+1; a=F(1,4);b=F(3,4)
 A=[[(b**(i+j+1)-a**(i+j+1))/(i+j+1) for j in range(n)] for i in range(n)]
 v=[F(0)]+[F((-1)**j,j+2) for j in range(1,L+1)]+[F(0)]*L
 u=solve(A,v)
 assert [sum(a*b for a,b in zip(row,u)) for row in A]==v
print("15 exact Chebyshev coefficient systems and 10 Gram moment systems passed.")

