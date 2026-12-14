#!/usr/bin/env python3
"""Replay the prescribed-trace guard and suffix tests, not the external near-full path theorem."""
import random
from functools import lru_cache
rng=random.Random(12142026)
def pick(p,P,D):
 while 1:
  z=rng.randrange(p)
  if z not in P|D:return z
def solve(p,m,l,extra,special):
 U=[0];I=set();chars=[]
 for _ in range(2*m+l):
  while 1:
   a=rng.randrange(1,p)
   if a in I or (a+U[-1])%p in U:continue
   chars.append(a);I.add(a);U.append((a+U[-1])%p);break
 if special:
  U=[(2*m+l-i//2 if i%2 else i//2) for i in range(2*m+l+1)]
  chars=[(v-u)%p for u,v in zip(U,U[1:])]
 P={(u-U[l])%p for u in U[l:]};D=set(chars[l:])
 L={(u-U[l])%p for u in U[:l]};I=set(chars[:l]);T=[(u-U[l])%p for u in U[l:]]
 assert len(D)==2*m and not D&I and not P&L
 def arcs(F,A):
  return {(u,v) for u in F for v in F if (v-u)%p in A}
 initial=arcs(P,D);OK=initial.copy()
 def attempt(N,C,A):
  nonlocal OK
  if len(set(N))<len(N) or set(N)&(P|L):return False
  if len(set(C))<len(C) or set(C)&(D|I|{0}):return False
  Z=P|set(N);E=D|set(C)
  if arcs(Z,E)!=OK|A:return False
  P.update(N);D.update(C);OK|=A;return True
 for j in range(m):
  x,y=T[2*j+1:2*j+3]
  while 1:
   u=rng.randrange(p)
   if attempt([u],[(u-x)%p],{(x,u)}):break
  for h in chars[l+2*j:l+2*j+2]:
   while 1:
    z=rng.randrange(p);w=rng.randrange(p);v=(w+h)%p
    A={(y,z),(z,w),(w,v)}
    if -h%p in D:A.add((v,w))
    if attempt([z,w,v],[(z-y)%p,(w-z)%p],A):break
 if extra:
  while not attempt([rng.randrange(p)],[],set()):pass
 bad={(v-u)%p for u in P for v in P}|I
 while len(D)<len(P)-1:
  d=pick(p,D,bad)
  if len(D)+2==len(P) and (sum(D)+d)%p in P|L:continue
  D.add(d)
 assert len(D)==9*m+extra and arcs(P,D)==OK
 k=sum(D)%p;X=-k%p;A=(X-sum(I))%p;M={(X+u)%p for u in P|L}
 assert A in M and -(sum(D|I))%p==A!=0 and 0 not in M and not D&I
 M.remove(A);R=D|I
 for c in chars[:l]:
  A=(A+c)%p;M.remove(A);R.remove(c)
 assert A==X and R==D and M=={(X+u)%p for u in P if u}
 # Independent minimax on all trace suffixes and all legal deviations.
 @lru_cache(None)
 def win(x,Y,B):
  return any(not win(v,Y-{v},B-{(v-x)%p}) for v in Y if (v-x)%p in B)
 calls=0
 for i,x in enumerate(T):
  x=(X+x)%p
  if m<=6:
   assert win(x,frozenset(M),frozenset(R))==bool(i%2)
  if i<2*m:
   M.remove((X+T[i+1])%p);R.remove(chars[l+i])
 return win.cache_info().currsize,len(initial)-2*m
if __name__=='__main__':
 count=cases=chords=0
 for p in (100003,1000003):
  for m in range(1,9):
   for l in (0,1,3,8):
    for extra in range(2):
     for t in range(3):
      n,c=solve(p,m,l,extra,t==0);count+=n;cases+=1;chords+=c
 print(cases,count,chords)
