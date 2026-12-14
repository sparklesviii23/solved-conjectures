"""02_three.md: two residual families in the F-permutation lemma. Python3 with assertions."""
if not __debug__:raise RuntimeError('assertions required')

from functools import lru_cache
from collections import defaultdict

# Relative vacancy masks: symmetric differences from the filled negative rays.
D=(4,2,2)
CAP=12
Z=((),(),(),())
advance=(1,1,0)
pair=(2,1,1)
none=(0,0,0)

def marks(s,delta,add,B):
    out=[]
    for v,d,b,p in zip(s,D,delta,add):
        if p is not None:
            if not (-d <= p < d+b): return None
            if (p<0) != (p in v): return None
            used=set(v) ^ {p}
        else: used=set(v)
        new=tuple(sorted(x-b for x in used.symmetric_difference(range(b))))
        if any(abs(x+0.5)>d for x in new): return None
        out.append(new)
    debt=tuple(sorted(B.items()))
    if sum(abs(2*x+1) for v in out for x in v)+len([x for x in B if x])>CAP:
        return None
    return tuple(out)+(debt,)

@lru_cache(None)
def details(s,op):
    if op=='Y' or isinstance(op,int):
        chosen=(None,0,None) if op=='Y' else (op,None,None)
        z=marks(s,none,chosen,dict(s[3]))
        return () if z is None else ((z,None,None),)
    delta={'U':none,'D':pair,'V':none,'W':pair,'A':none,'B':pair,'S':advance,'X':none,'E':pair}[op]
    out=[]
    for b in range(-3,4):
        # Record nominal counts consumed minus actual assignments.
        B=dict(s[3])
        h=-3 if op in ('U','D') else -2 if op in ('V','W') else -1 if op in ('A','B') else 0
        B[h]=B.get(h,0)+1
        B[b]=B.get(b,0)-1
        if op=='S':B={h-1:v for h,v in B.items()}
        B={h:v for h,v in B.items() if v}
        assert sum(B.values())==0
        if any(abs(h)>3 or (h<0 and v!=1 and not (h==-2 and v==2)) or (h>0 and v!=-1) for h,v in B.items()):
            continue
        if sum(h>0 for h in B)>2:continue
        for a in range(-D[0],D[0]+delta[0]):
            pos=(a,(a+b)//2,None) if (a+b)%2==0 else (a,None,(a-b-1)//2)
            z=marks(s,delta,pos,B)
            if z is not None:out.append((z,b,a))
    return tuple(out)

opletter={-3:'U',-2:'V',-1:'A'}
endletter={-3:'D',-2:'W',-1:'B'}
options={0:['U','S','X','Y','V','A'],1:['D','S','E','W','B'],2:['S',*range(-D[0],D[0])]}
Q=[Z]
phase={Z:0}
incoming=defaultdict(set)
for s in Q:
    for op in options[phase[s]]:
        for z,b,a in details(s,op):
            target=phase[s] if op=='S' else 2 if op=='Y' else 0 if op in ('E','W','B','D') else 1
            if z not in phase:
                Q.append(z)
                phase[z]=target
            assert phase[z]==target
            incoming[z].add(s)
def terminal(s):
    t,j,f,B=s
    w=phase[s]
    if w not in (0,1) or t!=tuple(range(w)) or B:return False
    for u in range(-5,6):
        v=w-1-u
        if ((u<0) != (u in j)) == ((v<0) != (v in f)):return False
    return True
todo=[s for s in Q if terminal(s)]
alive=set(todo)
goals=set(range(len(todo)))
print('goals',len(todo))
for z in todo:
    for s in incoming[z]-alive:
        alive.add(s)
        todo.append(s)
print('states',len(Q),len(alive),[sum(phase[z]==p for z in alive) for p in (0,1,2)],flush=True)
rank={s:k for k,s in enumerate(todo)}
G=[{op:{rank[z] for z,b,a in details(s,op) if z in rank} for op in options[phase[s]]}
    for s in todo]
def apply(X,op):
    return set().union(*(G[s][op] for s in X))

@lru_cache(None)
def simple(s,k):
    if not k:return {s}
    return apply(simple(s,k-1),'S')

loop={k:{s for s in range(len(G)) if s in simple(s,k)} for k in (4,8)}

@lru_cache(None)
def path(s,k,period):
    if not period:return simple(s,k)
    if not k:return {s} & loop[period]
    return (simple(s,k) & loop[period]) | apply(path(s,k-1,period),'S')

def stretch(X,k,period=0):
    return set().union(*(path(s,k,period) for s in X))

@lru_cache(None)
def step(s,k):
    if k<0:return (G[s]['S'],False)
    long=k>8
    U=stretch(G[s]['X'],k,8 if long else 0)
    for a in range(k+1):
        r=2*a-k
        if -D[0]<=r<D[0]:
            W=apply(path(s,a,4 if long else 0),'Y')
            W=stretch(W,k-a,4 if long else 0)
            U.update(apply(W,r))
    return apply(U,'E'), bool(U & goals)

def morph(X,k):
    return set().union(*(step(s,k)[0] for s in X)), any(step(s,k)[1] for s in X)

def nextpar(p,k):
    if k>=0: p^=1^(1<<(k%4))
    for _ in range(1 if k<0 else k%4):
        p=(p>>1)|((p&1)<<3)
    return min(p,p^15)


@lru_cache(None)
def vstep(s,k,h):
    long=k>8
    U=stretch(G[s][opletter[h]],k,8 if long else 0)
    for a in range(k+1):
        r=2*a-k-h
        if -D[0]<=r<D[0]:
            W=apply(path(s,a,4 if long else 0),'Y')
            W=stretch(W,k-a,4 if long else 0)
            U.update(apply(W,r))
    return apply(U,'E'), bool(U & goals)

def proof(even):
 seen=defaultdict(list)
 cases=[]
 def check(q,a,Y,odd=False,can_be_odd=False):
  terminal=(a in (3,5,7))if even else a>=3
  if terminal and can_be_odd is not None:
   if can_be_odd:
    assert q not in (0,6) or odd
   else:
    assert q not in (0,3) or Y&goals
  if even and a>=7:return
  b=a if even else min(3,a)
  assert Y
  t=(q,b)
  if any(Z<=Y for Z in seen[t]):return
  seen[t]=[Z for Z in seen[t]if not Y<Z]
  seen[t].append(Y)
  cases.append((q,b,Y))
 def seed(X,h,p):
  for k in ((1,2,3,4,5,7) if even else range(1,17)):
   q=nextpar(p^1^(1<<(h%4)),k)
   Y=set().union(*(vstep(s,k,h)[0]for s in X))
   odd=any(vstep(s,k,h)[1]for s in X)
   check(q,k,Y,odd,True)
 def repeat(X,h):
  seen=[]
  for _ in range(1000):
   if any(Y<=X for Y in seen):return
   seen.append(X);yield X
   X=apply(apply(X,opletter[h]),endletter[h])
  raise AssertionError('No pump')
 def initial(word):
  X={0}
  for i,h in enumerate(word):
   X=apply(X,(opletter if i%2==0 else endletter)[h])
  return X
 if even:
  from itertools import permutations
  X=set().union(*(initial(u)for u in set(permutations((-1,-2,-3,-3)))))
  for A in repeat(X,-3):
   for B in repeat(A,-2):seed(B,-2,12)
 else:
  seed(initial([-3,-2]),-1,6)
 for p,a,X in cases:
  if any(Z<X for Z in seen[p,a]):continue
  for k in range(-1,8-a if even else 17):
   q=nextpar(p,k)
   Y,odd=morph(X,k)
   b=a+(1 if k<0 else k)
   check(q,b,Y,odd,None if k==0 else k>0)
 print('even' if even else 'single',len(cases))
proof(False)
proof(True)
