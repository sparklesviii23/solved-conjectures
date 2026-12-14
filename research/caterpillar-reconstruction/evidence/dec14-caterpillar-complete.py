"""Finite-field regression of the complete.md fast-graph variation.

All operations on the planes below are by direct 2x2 minors of the
physical matrices; (1), (4), (5) are not used. Inputs are synthetic
unequal suffixes satisfying the local initial constraints only, not
claimed to be spectral collisions. Standard library only.
"""
from functools import lru_cache
from itertools import combinations, product
from random import Random
from collections import Counter
P=1000000007
L=70
zero=(0,)*L
one=(1,)+zero[1:]
pairs=list(combinations(range(4),2))
def add(x,y): return tuple((a+b)%P for a,b in zip(x,y))
def sub(x,y): return tuple((a-b)%P for a,b in zip(x,y))
def mul(x,y):
 z=[0]*L
 for i,a in enumerate(x):
  if a:
   for j,b in enumerate(y[:L-i]):
    z[i+j]+=a*b
 return tuple(a%P for a in z)
def const(x): return (x%P,)+zero[1:]
def scale(x,c): return tuple(a*c%P for a in x)
def order(x): return next((j for j,y in enumerate(x)if y),L)
def term(A,i,j):
 if i==j:return zero
 if i>j:return scale(A[pairs.index((j,i))],-1)
 return A[pairs.index((i,j))]
K=[[int(i!=j) for j in range(4)]for i in range(4)]
K2=[[K[i][u]*K[j][v]-K[j][u]*K[i][v]for u,v in pairs]for i,j in pairs]
@lru_cache(None)
def weights(f):
 d=[i+f*(i==0) for i in range(4)]
 e=sum(sorted(d)[:2])
 B=[]
 for i in range(4):
  z=[j for j in range(4)if j!=i]
  x=one
  for _ in range(f):
   y=[0]*L
   for j in z:
    for k,a in enumerate(x[:L-j+z[0]]):
     y[k+j-z[0]]+=a
   x=tuple(u%P for u in y)
  B.append(x)
 return [(zero[:d[i]+d[j]-e]+mul(B[i],B[j]))[:L] for i,j in pairs]
def step(f,A):
 U=[mul(x,y) for x,y in zip(A,weights(f))]
 return [tuple(sum(y*c for y,c in zip(z,row))%P for z in zip(*U))for row in K2]
def seed(T):
 # Start with low all-ones frame and use enough steps for the needed jets.
 M=[[0,1],[1,0],[1,1],[1,1]]
 A=[const(M[i][0]*M[j][1]-M[i][1]*M[j][0]) for i,j in pairs]
 for _ in range(7): A=step(T,A)
 return A
def graph(A,high):
 k=2 if high else 0
 rows=(0,3)if high else(2,3)
 b=term(A,1,k)
 assert b[0]
 return b,[term(A,i,j) for r in rows for i,j in ((r,k),(1,r))]
def lead(A,B,high):
 b,F=graph(A,high);c,G=graph(B,high)
 U=[sub(mul(g,b),mul(f,c))for f,g in zip(F,G)]
 d=min(map(order,U))
 assert d<=L-4
 h=pow(b[0]*c[0],-1,P)
 return d,[tuple(z*h%P for z in a[d:d+3]) for a in U]
def coeff(A):
 b,F=graph(A,True)
 c=pow(b[0],-1,P)
 def calc(f):
  t0=f[0]*c%P;t1=(f[1]-t0*b[1])*c%P
  return ((f[2]-t0*b[2]-t1*b[1])*c+P//2)%P-P//2
 return calc(F[3]),calc(F[2])
def update(s,u,v,H):
 return {
 'A':(('B',u,v,2),('E',u,v-u,1)),
 'B':(('A',u,v,1),('C',u-v,-u,1)),
 'C':(('A',u,-u,1),('D',u,v,2)),
 'D':(('A',-v,v-u,1),('C',u,v,1)),
 'E':(('A',u,-u,1),('F',u,v-u,2)),
 'F':(('B',u,v,2),('E',u,v-u,1))}[s][not H]
def check(A,B,s,u,v,d,r,D):
 H=s in 'AB'
 k,vals=lead(A,B,H)
 assert k==d,(s,u,v,k,d)
 if s in 'AF': c=(u,v);a=(0,1)
 if s=='B': c=(v,u);a=(0,0)
 if s=='C': c=(v,u);a=(1,0)
 if s=='D': c=(u,v);a=(0,0)
 if s=='E': c=(v,u);a=(2,0)
 X=3*r-2;Y=1-3*r
 U=(Y,-X if H else -1)
 w=[];t=[]
 for i in range(2):
  for j in range(2):
   z=vals[2*i+j]
   assert not any(z[:a[j]]),(s,u,v,z,a)
   w.append(z[a[j]])
   t.append(D*U[i]*c[j]%P)
 assert t==w or t==[(-x)%P for x in w],(s,u,v,d,w,t)

# To initialize the inverse row, start with the terminal q=0 values;
# only a fixed number of coefficients are used, and either terminal
# zero-mode contributes the same here.
def rho_step(f,R):
 d=[i+f*(i==0)for i in range(4)];e=max(d)
 # To avoid fractions multiply by product of the three complementary B's.
 y=[one]*4

 for i in range(4):
  z=[j for j in range(4)if j!=i]
  for _ in range(f):
   for j in range(4):
    if i==j:continue
    y[j]=tuple((a+b+c)%P for a,b,c in zip(*[(zero[:p-z[0]]+y[j])[:L]for p in z]))
 A=[mul((zero[:e-w]+x)[:L],r) for x,w,r in zip(y,d,R)]
 return [tuple((sum(ys)-3*ys[j])%P for ys in zip(*A))for j in range(4)]
def rowcheck(A,R,s,u,v,m,r,D,i):
 high=s in 'AB'
 b,F=graph(A,high)
 if high:x,y,z,w=F;U,V=[R[1],R[2]];r0=R[0]
 else:x,y,z,w=F;U,V=[R[1],R[0]];r0=R[2]
 a1=add(mul(U,b),add(mul(r0,x),mul(R[3],z)))
 a2=add(mul(V,b),add(mul(r0,y),mul(R[3],w)))
 h=pow(sum(z[0]for z in R)*b[0],-1,P)*D%P
 if s in 'AF': c=(u,v);a=(0,1)
 if s=='B': c=(v,u);a=(0,0)
 if s=='C': c=(v,u);a=(1,0)
 if s=='D': c=(u,v);a=(0,0)
 if s=='E': c=(v,u);a=(2,0)
 w=[];t=[]
 assert min(order(a1),order(a2))==m,(s,u,v,m,order(a1),order(a2))
 for j,z in enumerate((a1,a2)):
  assert not any(z[m:m+a[j]]),(s,u,v,m,i,j,z[m:m+3])
  w.append(z[m+a[j]]*h%P)
  t.append(c[j]*pow(3,i+1,P)%P)
 assert t==w or t==[(-x)%P for x in w],(s,u,v,m,w,t)
def main():
 rng=Random(1357911)
 C=Counter(); cases=0
 base=[seed(t)for t in [0,1]]
 @lru_cache(None)
 def plane(V):
  if len(V)==1:return base[V[0]]
  return step(V[0],plane(V[1:]))
 @lru_cache(None)
 def rho(V):
  if len(V)==1:return [one,one,one,const(-2)]
  return rho_step(V[0],rho(V[1:]))
 heads=[(0,0),(3,0),(3,1),(3,2),(3,3),(3,6),(4,),(5,),(8,)]
 def tail():return tuple(rng.choice((0,1,2,2,2,3,4,5,8))for _ in range(3))
 for count in range(126):
  g=heads[count%len(heads)]
  h=g if len(g)>1 else rng.choice(heads[-3:])
  V=g+tail()+(count%2,);W=h+tail()+(count%2,)
  a,b=(9,18) if g[0]==0 else (12,39)
  A=plane(V);B=plane(W)
  x,y=coeff(A);X,Y=coeff(B)
  u=b-a;v=-(b-a) if g[0]==0 else b-a+X-x
  A=step(a,A);B=step(b,B)
  s='A' if g[0]==0 else 'B';d=3;r=0;D=1
  check(A,B,s,u,v,d,r,D);cases+=1
  word=[rng.choice((0,0,3,6)) for _ in range(11)]
  if count<32:word=[3*((count>>j)&1) for j in range(5)]+word[5:]
  aux=g[0]!=0 and 0 in word and word.index(0)%2==0
  if aux:
   R=rho((b,)+W);s='A';u=v=1;d=a-2
   rowcheck(A,R,s,u,v,d,r,D,0)
  for i,f in enumerate(word):
   C[aux,s,bool(f)]+=1
   s,u,v,j=update(s,u,v,bool(f));d+=j
   X,Y=3*r-2,1-3*r
   if f==0:r=1;D*=abs(Y)
   elif f==3:r=3*r-1
   else:r=0;D*=abs(X)
   A=step(f,A);B=step(f,B)
   if aux:
    d+=max(f-3,0)+(f==0)
    R=rho_step(f,R)
    rowcheck(A,R,s,u,v,d,r,D,i+1)
   else: check(A,B,s,u,v,d,r,D)
   cases+=1
 print(cases,sorted(C.items()))
if __name__=='__main__':main()
