from functools import lru_cache

@lru_cache(None)
def autom(p,t,hard=False):
 a=p&1;z=p>>1&1;y=p>>2
 P=p.bit_count()
 def init(m):return m,m,int(m!=0)
 def advance(q,s):
  i,v,j=q;return i,s,min(3,j+(s!=0 and not v&s))
 def bad(q):
  i,v,j=q;tlast=((v>>1)|((v&1)<<1)) if t else v
  return j>=2+int(bool(i&tlast))
 def nextcol(Q,s):
  H,G,S=Q
  return (advance(H,s),advance(G,s),
          frozenset(advance(q,s) for q in S)|frozenset(advance(G,s^i) for i in [1,2] if i&s))
 def end(Q):return bad(Q[0]) and (any(map(bad,Q[2]))!=hard)
 start=init(2*y),init(2*y+1),frozenset([init(1)]) if y else frozenset()
 start=start,-1,False,0,0,0
 Y=1+P; J=3-P; Z=6
 def step(A,b):
  Q,c,f,i,j,h=A
  i=min(i+1-b,Y);j=min(j+b,J);h=min(h+1,Z)
  if c<0:return nextcol(Q,a+2*b),2,False,i,j,h
  if c==2:
   smask=(z*2+b) if t else z+2*b
   return Q,b,i==Y and j==J and h==Z and end(nextcol(Q,smask)),i,j,h
  return nextcol(Q,c+2*b),2,False,i,j,h
 D={start:0};A=[start];E=[];L=[]
 for q in A:
  e=[]
  for b in [0,1]:
   x=step(q,b);u=D.setdefault(x,len(A))
   if u==len(A):A.append(x)
   e.append(u)
  E.append(e);L.append(int(q[2]))
 def refine(J):
  M={};Y=[]
  for i,(a,b) in enumerate(E):
   T=L[i],J[a],J[b];Y.append(M.setdefault(T,len(M)))
  return Y
 J=L
 while True:
  G=refine(J)
  if G==J:break
  J=G
 B=[None]*(max(G)+1);F=set()
 for i,(a,b) in enumerate(E):
  B[G[i]]=(G[a],G[b])
  if L[i]:F.add(G[i])
 return B,F

def splits(Q,T,d):
 X,Y=Q
 if d==0:return T[X],T[Y]
 return (T[X][0],T[Y][0]),(T[X][1],T[Y][1])
def badwords(Q,T,F,d,N):
 # u is state without chosen slot, v with it; U includes deletions of one residual 1.
 (u0,u1),(v0,v1)=splits(Q,T,d)
 e0=(u0,v0,frozenset(),0)
 e1=(u1,v1,frozenset({v0}),1)
 A=[e0,e1];D={e0:'0',e1:'1'}
 for e in A:
  u,v,U,c=e
  if u in F and not F&U and c==N:return D[e]
  for b in [0,1]:
   R=(T[u][b],T[v][b],frozenset(T[w][b] for w in U)|(frozenset({T[v][0]}) if b else frozenset()),min(c+b,3))
   if R not in D:D[R]=D[e]+str(b);A.append(R)

def checkvd(T,F):
 s=T[0];G={};stack=[(s,2),(s,3)];M={q:"" for q in stack}
 for q,j in stack:
  G[q,j]={}
  for d in (0,1):
   if badwords(q,T,F,d,j):continue
   V=set()
   for h,r in enumerate(splits(q,T,d)):
    for w in (2,3):
     if min(w+h,3)==j:
      V.add((r,w))
      if (r,w) not in M:stack.append((r,w));M[(r,w)]=M[(q,j)]+str(2*d+h)
   G[q,j][d]=V
 Z=set(G)
 while True:
  V={q for q in Z if any(v<=Z for v in G[q].values())}
  if V==Z:break
  Z=V
 return len(T),len(G),len(Z),((s,2) in Z and (s,3) in Z),[(q,M[q]) for q in G if not G[q]]

def initial(t,p,h):
 assert not p&h
 U,F=autom(p,t);V,G=autom(p|h,t)
 R=[autom((p|h)^r,t) for r in (1,2,4) if r>h and p&r]
 A=[(0,0,frozenset(),tuple(0 for _ in R),0)]
 seen=set(A)
 for u,v,S,w,c in A:
  alt=bool(S&G) or any(x in H for x,(_,H) in zip(w,R))
  if u in F and not (p==3 and h==4 and c<=2):assert alt,(p,t,h,u,v,w,c)
  for b in (0,1):
   J=frozenset(V[j][b] for j in S)
   if b:J|=frozenset([V[v][0]])
   z=U[u][b],V[v][b],J,tuple(B[x][b] for x,(B,_) in zip(w,R)),min(3,c+b)
   if z not in seen:seen.add(z);A.append(z)
 return len(A)

def terminal(t):
 # Hard B + marked free slot. Output may drop any other B element.
 U,F=autom(7,t,True);V,G=autom(7,t)
 R=[autom(7^r,t) for r in (1,2,4)]
 A=[(0,0,frozenset(),(0,0,0),False)]
 seen=set(A)
 for u,v,S,w,c in A:
  if u in F and c:
   assert S&G or any(x in H for x,(_,H) in zip(w,R)),(u,v,S,w,c)
  for b,d in ((0,0),(1,1),(0,1)):
   if c and d!=b:continue
   J=frozenset(V[j][d] for j in S)
   if b:J|=frozenset([V[v][0]])
   z=U[u][b],V[v][d],J,tuple(B[x][d] for x,(B,_) in zip(w,R)),c or d!=b
   if z not in seen:seen.add(z);A.append(z)
 return len(A)

def check_literals():
 # Independent direct graph regression. Mask bit 2*i+r is row r at column i.
 def bits(A):
  while A:
   y=A&-A;yield y;A-=y
 checked=0
 for t in (0,1):
  for n in range(5,9):
   K=2*n
   @lru_cache(None)
   def connected(D):
    X=D&-D
    q=D^X
    while X:
     v=X&-X;X^=v;i=v.bit_length()-1
     r=(i+2) if i<K-2 else ((i+2-K)^t)
     l=(i-2) if i>=2 else ((i-2+K)^t)
     Y=q&((1<<l)|(1<<r)|(1<<(i^1)));X|=Y;q^=Y
    return not q
   indices=[3]+list(range(4,K-2))+[K-1-t]
   for D in range(0,1<<K,2):
    p=((D>>2)&1)|(((D>>(K-2+t))&1)<<1)|(((D>>1)&1)<<2)
    disconnected=3<=D.bit_count()<=K-5 and not connected(D)
    easy=disconnected and any(not connected((D^z)|1) for z in bits(D))
    for hard in [False,True]:
     T,F=autom(p,t,hard)
     u=0
     for i in indices:u=T[u][D>>i&1]
     assert (u in F)==(disconnected and bool(easy)!=hard)
    checked+=1
 return checked

if __name__=="__main__":
 print('graph masks checked:',check_literals())
 for t in (0,1):
  print('twist:',t)
  print('initial split products:',[initial(t,p,h) for h in (1,2,4) for p in range(8) if not p&h])
  print('hard final product:',terminal(t))
  for p in range(2,8):
   a,b,c,ok,bad=checkvd(*autom(p,t))
   print('mask / DFA states / decision states / viable:',p,a,b,c)
   assert b==c and ok and not bad
