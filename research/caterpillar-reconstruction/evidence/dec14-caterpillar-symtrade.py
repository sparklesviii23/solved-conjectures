from fractions import Fraction as Q
def vp(a,p):
 assert a and p>1
 v=0
 while a%p==0:a//=p;v+=1
 return v
def pw(a,b):return Q(a)**b
def isp(n,b=-3):
 if not n or n.denominator!=1:return None
 n=n.numerator
 if abs(n)==1:return 0 if n==1 else None
 v=vp(n,abs(b))
 if b**v==n:return v
# j,z are slopes, i,k offsets; a is the zero-slope exponent.
def table(C=506):
 hits=set()
 for j in range(1,C+1):
    for z in range(1,C+1):
       if j!=z:
          i=-1-vp(j-z,3)
          M=Q(1)-pw(-2,j)*pw(-3,i)+pw(-2,z)*pw(-3,i)
          if (a:=isp(M)) is not None and a:hits.add((a,i,j,i,z))
       w=1+vp(j,3)
       D=1-(-2)**j
       for a in range(1,w+1):
          M=Q((-3)**a-D,(-2)**z)
          if (k:=isp(M)) is not None and k:hits.add((a,0,j,k,z))
       k=w
       M=Q(D+(-2)**z*(-3)**k)
       if (a:=isp(M)) is not None and a:hits.add((a,0,j,k,z))
 return sorted(hits)

from functools import lru_cache
def val(n,p):
 if not n:return None
 return vp(abs(n.numerator),p)-vp(n.denominator,p)
@lru_cache(None)
def minweight(a,b,budget=8):
 # Min l1 of a Laurent polynomial with individual digits bounded by 4.
 if not a and not b:return 0
 if budget<=0:return 99
 k=min(h for h in (val(a,2),val(b,3)) if h is not None)
 c=a/pw(-2,k);d=b/pw(-3,k)
 x=(3*(int(c.numerator)%2)-2*int(d.numerator)*pow(int(d.denominator),-1,3))%6
 best=99
 for j in (x,x-6):
    if j==0 or abs(j)>min(4,budget):continue
    tail=minweight(a-j*pw(-2,k),b-j*pw(-3,k),budget-abs(j))
    best=min(best,abs(j)+tail)
 return best
def make(t):
 a,i,j,k,l=t
 return ((0,0,1),(0,a,-1),(j,i,-1))+(((l,k,1),) if l>=0 else ())
def wt(A,B,until=None):
 # Test each slope of Z on the principal coset independently.
 W=[]
 for p in (2,3):
    q=-p
    T=[Q(0)]*(1+max(j for j,_,_ in A)+max(j for j,_,_ in B))
    for j,i,s in A:
        for v,k,t in B:
            T[j+v]+=s*t*pw(q,i+k)
    last=0;Y=[]
    for x in T: 
        last=(x+last)/(1+q)
        Y.append(last)
    if until is None:assert Y[-1]==0,(A,B,p,Y)
    W.append(Y[:until])
 return [minweight(x,y) for x,y in zip(*W)]
def root(A,p):
 q=-p
 return sum(s*pw(q,i)*(1+q)**j for j,i,s in A)
def tab():
 raw=table(506)+[(1,0,2,0,-1),(2,0,3,0,-1)]
 assert [t for t in raw if not root(make(t),2)]==[(2,0,1,1,1)]
 return [make(t) for t in raw if root(make(t),2)]
from itertools import product
def balls(J=3,w=15):
    # All B candidates through slope J-1; J,J+1 represent late parities.
    out=set()
    for signs in [(-1,), (1,), (-1,-1), (-1,1),(-1,-1,1)]:
        k=len(signs)
        offsets=set(product(range(-2,3),repeat=k))
        if k==3:
            for i in range(3):
                for u in range(-w,w+1):
                    offsets.add(tuple(u if j!=i else 0 for j in range(3)))
        for O in offsets:
            for R in product(range(J+2),repeat=k):
                if any(j==0 and i<=0 for i,j in zip(O,R)):continue
                if k>=2 and signs[:2]==(-1,-1) and (R[0],O[0])>(R[1],O[1]):continue
                B=((0,0,1),)+tuple(zip(R,O,signs))
                if root(B,2):continue
                B=B[:1]+tuple(sorted(x for x in B[1:] if x[0]<J))
                if any((j,i,-s) in B for j,i,s in B):continue
                out.add(B)
    return sorted(out)

def verify():
    w=120
    T=tab()
    assert all(-2<=i<=6 and j>=0 for A in T for j,i,s in A)
    assert all(len(A)>=3 and max(j for j,_,_ in A)>=2 for A in T)
    assert len(T)==19 and all(root(A,3)==0 for A in T)
    print('nonmain A',len(T))
    S=balls(3,w)
    print('B prefixes',len(S))
    trials=0
    for A in T:
       for B in S:
           if (0,1,1) in B:continue
           d=wt(A,B,3)
           trials+=1
           if sum(d)<=8:
               assert B==((0,0,1),(0,2,-1),(1,0,-1),(1,1,1)),(A,B,d)
    print('weight tests:',trials)
if __name__=='__main__':verify()
