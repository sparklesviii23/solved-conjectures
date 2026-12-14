import sympy as s
import numpy as np
from itertools import combinations
X=s.symbols('x:4')
w=[sum(X[i:]) for i in range(4)]
E=sum(t*t for t in w)
T=s.Rational(1+3*s.Rational(7825,10000),4)*sum(w)**2
A=(T-E)/2
E2=s.Rational(4,5)*sum(i*i*j*j for i,j in combinations(w,2))
r=s.prod(w)
W=[s.prod(w[:i]+w[i+1:])**2 for i in range(4)]
base=[-(A*A-E2)**2, (8*T*A-4*(A*A-E2))*r,-4*r**2]+[4*T*t for t in W]
def matrix(d=0):
 p=[s.Poly(y*sum(w)**d,*X).as_dict() for y in base]
 return {k:[v.get(k,0) for v in p] for k in p[0]}
from math import comb
from functools import lru_cache
ks=list(combinations(range(11),3))
ks=[(a,b-a-1,c-b-1,10-c) for a,b,c in ks]
@lru_cache(None)
def split(i,j):
 M=np.zeros((len(ks),len(ks)),int)
 for row,k in enumerate(ks):
  for a in range(k[j]+1):
   l=list(k);l[i]+=a;l[j]-=a
   M[row,ks.index(tuple(l))]=comb(l[i],a)*2**(8-k[j])
 return M
p=matrix()
def pol(t):
 a=s.Poly(t,*X).as_dict()
 return np.array([a.get(k,0) for k in ks])
R=np.array([p[k] for k in ks],float)
K=np.stack([pol((E2-A*A)*sum(w)**4),pol(6*r*sum(w)**4),pol(-A*sum(w)**6)],1).astype(float)
def vec(z,e):
 y=.4-.26*e; low=1.46*z*y
 short=3*z-1.44-e
 b=np.array([z-max(0,min(z-low,short-j*(z-low))) for j in range(4)])[::-1]
 return [1,np.sqrt(z*y),z*y,*b]
Z=np.array([vec(z,e) for z in np.linspace(.5075,.579,8) for e in np.linspace(-.4,.3,100) if 1.44+e<=3*z]).T
from scipy.optimize import linprog
def exps(d):
 return [(a,b-a-1,c-b-1,d+2-c) for a,b,c in combinations(range(d+3),3)]
L=[]
for d,p in [(4,E2-A*A+2.4*r),(6,-A)]:
 poly=s.Poly(p,*X).as_dict()
 for k in exps(d):
  L.append([poly.get(tuple(i-j for i,j in zip(h,k)),0) for h in ks])
L=np.array(L,float).T
for depth in range(5):
 a=R.copy();b=L.copy()
 mats=[np.eye(len(ks))]
 for j in range(depth):
  i,k=[(2,3),(1,3),(0,3),(2,3)][j]
  mats=[split(u,v)/256@m for m in mats for u,v in [(i,k),(k,i)]]
 M=np.vstack(mats)
 t=linprog(np.ones(len(L.T)),A_ub=-M@L,b_ub=(M@R@Z).min(1)-.0001*np.maximum(1,(M@R)[:,3:].sum(1)),method="highs")
 print(depth,t.success)
 if t.success:
  print([(i,round(float(x),6)) for i,x in enumerate(t.x) if x>1e-10]);break
