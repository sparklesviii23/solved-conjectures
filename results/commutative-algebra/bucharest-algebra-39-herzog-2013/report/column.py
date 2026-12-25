from itertools import combinations
from math import gcd, comb

def stair(A):
 w=max(A)
 r=w+1-len(A)
 O=[[] for i in range(w)]
 O[0]=[(0,0)]
 layers=[1]
 S={0}
 for d in range(1,r+2):
  T={s+a for s in S for a in A if 0<a<w}
  C=set()
  for s in sorted(T):
   i=s%w;p=s//w;q=d-p-int(i>0)
   if not any(u<=p and v<=q for u,v in O[i]):
    O[i].append((p,q));C.add(s)
  S=C
  layers.append(len(C))
  if not C:break
 return [sorted(Q) for Q in O],layers

def mac(a,d):
 b=0
 for i in reversed(range(1,d+1)):
  if not a: break
  n=i
  while comb(n+1,i)<=a:n+=1
  a-=comb(n,i);b+=comb(n,i+1)
 return b

def van(O,m):
 w=len(O)
 B=[[] for _ in O]; X=[[] for _ in O]
 for i,Q in enumerate(O):
  c=0;U={}
  while 1:
   c+=1
   j=(i-c*m)%w
   a=(j+c*m-i)//w;b=a+c+int(i>0)-int(j>0)
   for p,q in O[j]:
    P=p+a;Y=max(0,q-b)
    U[P]=min(Y,U.get(P,Y))
   if any(v==0 and k<=a for k,v in U.items()):break
  q1=q2=w+1;T=dict(Q)
  for p in sorted(set(U)|set(T)):
   q1=min(U.get(p,w+1),q1)
   q2=min(T.get(p,w+1),q2)
   if q1<w+1 and (not X[i] or X[i][-1][1]>q1):X[i].append((p,q1))
   v=max(q1,q2)
   if v<w+1 and (not B[i] or B[i][-1][1]>v):B[i].append((p,v))
 return sum(len(t) for t in B),sum(len(t) for t in X),B,X

def test(w,full=False):
 best={}
 for E in range(1,w):
  r=w-E-1
  for a in combinations(range(1,w),E):
   A=(0,)+a+(w,)
   if gcd(*A)>1:continue
   O,l=stair(A)
   delta=sum(l)-w
   excess=sum(mac(u,d) for d,u in enumerate(l) if d>=2)
   D=sum(z[0][0]+z[0][1] for z in O)
   for m in range(w+1,2*w+1) if full else [2*w]:
    if full:N,U,*_=van(O,m);N-=w;U-=w
    else:N=U=0
    gap=r*E+r*(r+1)//2
    for name,val in dict(delta=delta,excess=excess,UD=N+delta+excess-D,N=N,U=U,
                      slack=gap-(w-1+delta+excess+N) if r else -1,acc=delta+excess+N,
                      mag=delta+excess+D-gap,penalty=delta+excess-gap).items():
     k=(name,E if full else 0)
     if name=='slack':val=-val
     best[k]=max((val,A,m,delta,excess,N,D,gap),best.get(k,(-100000,)))
 for k,v in best.items():
  if full and k[0] not in ['slack','mag']: continue
  print(w,k,v)
if __name__=='__main__':
 import sys
 test(int(sys.argv[1]),len(sys.argv)>2)
