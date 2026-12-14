from collections import defaultdict,deque
sy='.abX'
q1={0:'.abX',-2:'b.Xa',-1:'a.Xb',-4:'Xb.a',1:'.baX'}
q2={-4:'.abX',1:'b.aX',0:'ab.X',-2:'.bXa',-1:'.aXb'}
def step(s,x):
 if s==-4:return -4
 if s==4:return x or 4
 if not x:return 0
 return x if s&x else -4
def dis(s,t):return s==-4
def cmp(s,a,b,r):
 q=r.get(s,'.abX')
 return (q.index(sy[a])>q.index(sy[b]))-(q.index(sy[a])<q.index(sy[b]))
def nxt(b,L,a,v,r,pin=False):
 W=set()
 for c,mask,d in ((b,0,0),*L):
   for rem in (0,1,2):
    if rem and (pin and rem==1 or mask&1 or not rem&v):continue
    for add in (0,1,2):
     if add and (mask&2 or add&v or not add&a):continue
     w=v-rem+add
     nd=d or cmp(c,w,v,r)
     md=mask+bool(rem)+2*bool(add)
     if nd<1 and md:W.add((step(c,w),md,nd))
 return frozenset(W)
def prove(r,t):
 init=(4,4,0,frozenset(),False,0)
 queue=deque([init]);nodes={init:0};edges=[];target=[]
 while queue:
  cur=queue.popleft();i=nodes[cur]
  p,b,c,L,diff,k=cur
  if k>=3 and diff and c<0 and dis(p,t) and dis(b,t) and not any(m==3 and dis(z,t) for z,m,j in L):
   target.append(i)
  for a in range(4):
   for v in range(4):
    if t and i==0 and (not (a&1) or not (v&1)):continue
    j=c or cmp(b,a,v,r)
    if j>=1: continue
    R=nxt(b,L,a,v,r,i==0 and t)
    if (-4,3,-1) in R: continue
    y=(step(p,a),step(b,v),j,R,diff or bool(v&~a),min(3,k+v.bit_count()))
    if y not in nodes:
      nodes[y]=len(nodes);queue.append(y)
    edges.append((i,nodes[y],a.bit_count()-v.bit_count()))
 reach=set(target)
 while True:
  s=len(reach)
  reach.update(i for i,z,w in edges if z in reach)
  if len(reach)==s:break
 E=[e for e in edges if e[1] in reach]
 D={0:0}
 for _ in range(len(reach)+1):
  old=D.copy()
  for i,z,w in E:
   if i in D and (z not in D or D[z]<D[i]+w):D[z]=D[i]+w
  if D==old:break
 assert reach==set(D) and D[0]==0
 assert all(D[z]>=D[i]+w for i,z,w in E)
 assert max(D[v]for v in target)<0

 print(t,len(nodes),len(edges),len(target),len(reach),len(E),max(D[v]for v in target))

if __name__=='__main__':
 prove({4:'aXb.'},0)
 prove({4:'aXb.'},1)
