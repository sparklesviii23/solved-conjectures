'''Independent rational check; SymPy DomainMatrix rank uses exact arithmetic over QQ.'''
from itertools import combinations
from math import comb
from sympy import ZZ
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.sdm import SDM

def subs(n,k):return [sum(1<<a for a in I) for I in combinations(range(n),k)]
def rank(mat,nr,nc):
 return DomainMatrix.from_rep(SDM(mat,(nr,nc),ZZ)).to_field().rank()
def verify(n,r,s):
 holes={((1<<r)-1)<<(j*r) for j in range(s)}; bases=set(subs(n,r))-holes
 # Basis exchange axiom, exact; every subset of size r−1 extends.
 for B in bases:
  for C in bases:
   for e in range(n):
    if (B&~C)>>e&1: assert any((B^(1<<e)^(1<<f)) in bases for f in range(n) if (C&~B)>>f&1)
 assert all(any(A&B==A for B in bases) for A in subs(n,r-1))
 h0=[1];hb=[1]
 for k in range(1,r+1):
  S=subs(n,k);T=subs(n,r-k);U=subs(n,k-1)
  A={i:{j:1 for j,t in enumerate(S) if z&t==0 and z|t in bases} for i,z in enumerate(T)}
  h0.append(rank(A,len(T),len(S)))
  AB={i:{**v,**{len(S)+j:1 for j,u in enumerate(U) if T[i]&u==0}} for i,v in A.items()}
  hb.append(rank(AB,len(T),len(S)+len(U)))
 d=[x-y for x,y in zip(hb,h0)];target=[0 if k==0 or 2*k>=r else 1 if k==1 else s*comb(r,k-1) for k in range(r+1)]
 assert d==target,(d,target)
 print(f'n={n} r={r} s={s} h0={h0} hb={hb} delta={d}',flush=True)
if __name__=='__main__':
 for x in [(6,4,1),(8,3,2),(8,5,1),(9,6,1),(13,5,2)]:verify(*x)
