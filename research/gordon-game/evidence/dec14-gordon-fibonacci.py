"""Fixed-reserve obstruction for the cyclic Gordon game. Python >=3.10.
No libraries outside the Python standard library. Run with assertions on.
"""
from math import gcd,prod
from heapq import heappush,heappop
class Poly(dict):
    def __init__(self,x):
        if type(x)==int:x={} if not x else {(0,0,0,0):x}
        dict.__init__(self,x)
    def __add__(self,other):
        p=Poly(self)
        for k,w in Poly(other).items():
            p[k]=p.get(k,0)+w
            if not p[k]:del p[k]
        return p
    __radd__=__add__
    def __neg__(self):return Poly({k:-w for k,w in self.items()})
    def __sub__(self,other):return self+(-other)
    def __rsub__(self,other):return -self+other
    def __mul__(self,other):
        p=Poly(0)
        for k,w in Poly(other).items():
            for j,h in self.items():
                u=tuple(a+b for a,b in zip(k,j))
                p[u]=p.get(u,0)+w*h
                if not p[u]:del p[u]
        return p
    __rmul__=__mul__
    def __pow__(self,n):
        return prod([self]*n,start=Poly(1))
a,b,c,r=(Poly({tuple(int(i==j) for i in range(4)):1}) for j in range(4))
P={1:[0,1],2:[-1,1,0],3:[-3,0,3,-1],
   5:[-15,30,20,-30,-5,7],6:[-4,2,5,0,-5,2,0],
   7:[-777,-210,714,1155,-700,-945,763,-139]}
def H(n,x,y):return sum(w*x**(n-j)*y**j for j,w in enumerate(P[n]))
def Q(x,y):return y*y-x*y-x*x
for n,scale in zip(P,[1,1,2,22,4,638]):
 assert H(n,b,a+b)-H(n,a,b)==scale*a**n
assert Q(b,a+b)==-Q(a,b)
def tests(mask):
 aa,bb=((a,-r) if mask&1 else (-r,a),(b,-r-1) if mask&2 else (-r-1,b))
 d=aa[1]+bb[1]-r-1-c
 def eq(n):
   return H(n,*aa)+H(n,*bb)-H(n,c,c+1)-H(n,d,d+r)
 assert not eq(1)
 forms=[eq(n) for n in (2,3,5,6,7)]
 for x1,y1 in [(1,1),(1,-1),(-1,1),(-1,-1)]:
  for idx in range(2):
   i=Q(c,c+1);j=Q(d,d+r)
   if idx:i,j=j,i
   U=Q(*aa)-x1*i;V=Q(*bb)-y1*j
   yield (mask,x1,y1,idx),[U,V]+forms
def pv(f,order):
 return {(sum(k),*(k[i] for i in order)):w for k,w in f.items() if w}

def gen():
 for mask in range(4):
  F=a-r if mask&1 else a; G=b-r-1 if mask&2 else b
  d=(-r if mask&1 else a)+(-r-1 if mask&2 else b)-r-1-c
  C=c-1;E=d-r
  Q0=c+r;Q1=E-F
  targets=[
   [[a,Q0],[b+r,r+1,2*r+1],[b+r,Q0],[b+r,r+2],[a,b,a+r,Q0],[E,r+1,r],[r+1,2*r+1],[r+1,r,2*r+1,r+2]],
   [[b+r,a+r+1],[b+r,a+r+1],[a+r+1],[b+r,a+r+1,a-E,r+2],[a+r+1,r+1],[a+r+1,r,a-b,a-E],[b+r,a+r+1,r+1],[a+r+1,r+1]],
   [[a,Q0],[a,E,Q0],[r,Q0],[a,r+1],[a,G,a-G,r,Q0],[E-r,r,2*r+1],[a],[r+1,r,2*r+1]],
   [[a+r+1,Q1],[a,b,Q1],[b-F,b-r],[a-r,Q1],[b-F,r+1,2*r+1],[E-r,r,a-E],[E-r,Q1],[F-G,r+1,b-r]]
  ][mask]
  for (key,ss),tt in zip(tests(mask),targets):
   legal=[r,r-1,r+1,2*r+1,r+2,F-G,F,G,F+r,G+r,F+r+1,G+r+1,C,E,C-1,E-1,C-r,E-r]
   for fixed in ([a] if mask&1 else [])+([b] if mask&2 else []):
    legal += [fixed-z for z in (0,1,r,-r,-1-r,F,G,C,E)]
   assert all(v in legal+[Q0,Q1] for v in tt)
   yield key,ss,prod(tt)
   if Q0 in tt:
    yield (*key,'c'),ss+[Q0,G-1],C
   if Q1 in tt:
    yield (*key,'e'),ss+[Q1,F-2*r],a
# Input polynomials are equations on the desired point. Integer reductions
# accumulate every scalar divided out or multiplied into the test.
# Each stored row also implies its multiples by each of the four variables.
def rowcert(L,forms,goals):
 rows={};bad=1;todo=[];ctr=0
 def add(f):
  nonlocal ctr
  if not f:return
  ctr+=1
  leading=max(f)
  heappush(todo,(leading[0],len(f),ctr,f))
 def simplify(f):
  nonlocal bad
  g=gcd(*f.values())
  if g>1:
   bad*=g//gcd(g,bad)
   return {k:a//g for k,a in f.items()}
  return f
 def reduce(f):
  nonlocal bad
  while f:
   m=max(f);h=rows.get(m)
   if not h:break
   a=f[m];b=h[m];d=gcd(a,b)
   a//=d;b//=d
   bad*=b//gcd(b,bad)
   f={k:t*b for k,t in f.items()}
   for k,s in h.items():
    if (f[k] if k in f else 0)==a*s:del f[k]
    else:f[k]=f.get(k,0)-a*s
   if f:f=simplify(f)
  return f
 for f in forms:add(f)
 while todo:
  deg,_,_,f=heappop(todo)
  f=reduce(f)
  if not f:continue
  f=simplify(f)
  m=max(f);rows[m]=f
  if m[0]<L:
   for j in (1,2,3,4):
    add({(k[0]+1,k[1]+(j==1),k[2]+(j==2),k[3]+(j==3),k[4]+(j==4)):v for k,v in f.items()})
  if len(rows)%25==0:
   if not any(reduce(g)for g in goals):return abs(bad),len(rows)
 return (0 if any(reduce(g)for g in goals) else abs(bad)),len(rows)

# Rerun over a possibly composite modulus. If a pivot is not invertible,
# prove the reduced assertion separately for every prime in either factor.
def rowmod(L,forms,goals,M):
 rows={};todo=[];ctr=0
 def add(f):
  nonlocal ctr
  if not f:return
  ctr+=1
  leading=max(f);heappush(todo,(leading[0],len(f),ctr,f))
 def reduce(f):
  f={k:w%M for k,w in f.items() if w%M}
  while f:
   m=max(f);h=rows.get(m)
   if not h:break
   a=f[m]
   for k,s in h.items():
    t=(f.get(k,0)-a*s)%M
    if t:f[k]=t
    else:f.pop(k,None)
  return f
 for f in forms:add(f)
 while todo:
  deg,_,_,f=heappop(todo)
  f=reduce(f)
  if not f:continue
  m=max(f);g=gcd(f[m],M)
  if g>1: return rowmod(L,forms,goals,g)|rowmod(L,forms,goals,M//g)
  q=pow(f[m],-1,M);f={k:t*q%M for k,t in f.items()};rows[m]=f
  if m[0]<L:
   for j in (1,2,3,4):
    add({(k[0]+1,k[1]+(j==1),k[2]+(j==2),k[3]+(j==3),k[4]+(j==4)):v for k,v in f.items()})
  if len(rows)%30==0 and not any(reduce(g)for g in goals):return set()
 return {M} if any(reduce(g)for g in goals) else set()

def run(L):
 exceptions=set(); cases=0
 for key,ss,f in gen():
   g=0
   for order in ((0,1,2,3),(1,3,2,0)):
    forms=[pv(v,order) for v in ss]
    goals=[pv(f,order)]
    bad,count=rowcert(L,forms,goals)
    g=gcd(g,bad)
   assert g
   for l in (2,3,5,7):
    while g%l==0:g//=l
   bad=rowmod(L,forms,goals,g)
   if bad:print('requires tiny replay:',key,bad,flush=True)
   exceptions |= bad
   cases+=1
 assert cases==43 and exceptions=={11,13,19}
 print('Polynomial checks:',cases,'small residual moduli:',sorted(exceptions))

def tiny(p):
    # Try every full path starting at a source s, with or without
    # a designated initial fixed slot. Try cycles on all leftover vertices.
    from itertools import product
    for r in range(2,p-1):
        D=set(range(p))-{0,1,r}
        Y=set(range(p))-{0,-r%p,(-r-1)%p}
        U=D|Y
        options=[]
        for s,v in product(D,Y):
            if s==v:continue
            row=[s]
            while True:
                if v in row:
                    if v==s and (row[-1]+v)%p==row[1]:
                        options.append(set(row))
                    break
                if v not in Y:break
                row.append(v)
                if v not in D:
                    if s not in Y:
                        options.append(set(row))
                        f=(row[1]-s)%p
                        if f in D&Y and f not in row:
                            options.append(set(row)|{f})
                    break
                v=(row[-1]+row[-2])%p
        def cover(A):
            if not A:return True
            x=min(A)
            return any(x in T and T<=A and cover(A-T) for T in options)
        if cover(U):yield r
if __name__=='__main__':
 assert __debug__  # use python, not python -O
 for p in (5,7,11,13,19):
  z=list(tiny(p))
  assert z==([2,3] if p==7 else [])
  print('reserve replies at p =',p,':',z)
 run(8)
