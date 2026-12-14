from itertools import product
def k1(L):
 n=len(L);P={i for i in range(2,n,2) if L[i-1]=='A'};Q={i for i in range(1,n+1,2) if L[i-1]=='A'}
 t=-3;N=len(P)
 return N,sum(t**(N-len(P.intersection(range(i,j))))*(4+t**(len(Q.intersection(range(i,j)))+(L[i-1]=='B')+(L[j-1]=='B'))) for i in range(1,n+1) for j in range(i+1,n+1))
def mul(x,y):
 a,b,c=x;d,e,f=y;return a*d,a*e+b*d,a*f+b*e+c*d
def f(L):
 X=[(s,2*s*y-1,-2*y) for y in (-1,1) for s in (1,-1)]
 W=[tuple(sum(z)-u for z,u in zip(zip(*X),x)) for x in X]
 R=[(1,0,0)]*4
 for l in L[:-1]:
    if l=='B':R=[mul(v,w) for v,w in zip(R,W)]
    else:
      Z=[mul(x,r) for x,r in zip(X,R)]
      R=[tuple(sum(t)-z for t,z in zip(zip(*Z),r)) for r in Z]
 return tuple(sum(z)//4 for z in zip(*(mul(x,r) for x,r in zip(X,R))))

from fractions import Fraction
def check(R):
 gaps=tuple(2*x-1 for x in R)
 p=[1]
 for r in R:p.append(p[-1]+r)
 H=p[-1]
 L=''.join('BA' if i in p else 'AA' for i in range(1,H+1))
 n=len(L)
 N,kk=k1(L)
 assert H==n//2 and N==H-1
 t=-3
 dk=4*sum(t**(N-j+i) * (1 if i==j else 4) for i in range(N+1) for j in range(i,N+1))
 A=sum(Fraction(w*(w+1),2)+sum(Fraction(w*v,t**(j-i)) for j,v in enumerate(R) if j>i) for i,w in enumerate(R))
 assert kk==dk+H*t**H+(t+1)**2*t**(H-2)*A
 assert f(L)==(-t**N,0,-kk)
def replay():
 x=y=0
 for n in range(2,13,2):
    for l in product('AB',repeat=n-1):
        L=''.join(l)+'A'
        N,s=k1(L); h=f(L)
        assert h==(-(-3)**N,0,-s)
        x+=1
 for r in range(1,6):
    for R in product(range(1,5),repeat=r):
        check(R);y+=1
 print(x,y)
if __name__=='__main__':replay()
