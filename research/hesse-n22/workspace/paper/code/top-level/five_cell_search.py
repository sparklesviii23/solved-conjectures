from fractions import Fraction as F
from pathlib import Path
import numpy as np, cvxpy as cp,itertools,json
# Rationals, common row convention: effects are outer products of column vectors stored as rows.
p=Path('try')
rng=np.random.default_rng(27316)
G=[[F(i==j) for j in range(3)] for i in range(5)]
for it in range(17):
 i,j=(int(k) for k in rng.choice(5,2,False));t=F(int(rng.choice([-3,-2,2,3,5])),7);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
 G[i],G[j]=[c*x+s*y for x,y in zip(G[i],G[j])],[c*y-s*x for x,y in zip(G[i],G[j])]
G=sorted(G,key=lambda row:-sum(x*x for x in row))
G=[G[k] for k in [0,1,3,4,2]]
g=np.array(G,float);base=g.copy()
projs=[]
for idx in (0,2):
 e,V=np.linalg.eigh(g[idx:idx+2]@g[idx:idx+2].T)
 projs.append(V[:,1:2]@V[:,1:2].T)
print('weights',np.diag(g@g.T),flush=True)
nodes=[]
for phase in [1,1j,-1,-1j]:
 for t in [0,4/15,11/19]:
  nodes.append(phase*((1-t*t)+2j*t)/(1+t*t))
N=5;I=np.eye(3);v=cp.Variable()
Slist=list(itertools.combinations_with_replacement(range(5),3));cs=[];out=[0]*5;patterns=[]
for S in Slist:
 m=cp.Variable(nonneg=True);Z={}
 for j in sorted(set(S)):
  A=cp.Variable((3,3),hermitian=True);cs+=[A>>0,cp.real(cp.trace(A))==S.count(j)*m];out[j]+=A;Z[j]=A
 cs.append(sum(Z.values())==m*I);patterns.append((m,Z))
T=[cp.Parameter((3,3),hermitian=True) for i in range(5)]
C=[np.eye(3)*sum(abs(r)**2)/3 for r in g]
cs += [out[j]==C[j]+v*(T[j]-C[j]) for j in range(5)]
cs.append(v==.854)
pr=cp.Problem(cp.Minimize(0),cs)
def target(i,j):
 f=base.astype(complex).copy()
 for a,k in enumerate([i,j]):
  block=f[2*a:2*a+2];f[2*a:2*a+2]=(np.eye(2)+(nodes[k]-1)*projs[a])@block
 return [np.outer(r,r.conj()) for r in f]
def pack(A):
 A=(1-1e-5)*A+I/3*1e-5
 vals=[A[0,0].real,A[1,1].real]+[f for j,k in [(0,1),(0,2),(1,2)] for f in (A[j,k].real,A[j,k].imag)]
 return np.rint(1e9*np.array(vals)).astype(int).tolist()
answer={}
for i,j in itertools.product(range(12),repeat=2):
 # only real conjugation; chosen nodes closed under conjugation? t=1/5 maps to (1-t)/(1+t)=2/3 yes; 2/5 maps to 3/7 not 2/5: fix nodes to symmetric rational set below.
 ci,cj=[int(np.argmin(abs(np.array(nodes)-nodes[k].conjugate()))) for k in (i,j)]
 if abs(nodes[ci]-nodes[i].conjugate())<1e-10 and abs(nodes[cj]-nodes[j].conjugate())<1e-10 and (ci,cj)<(i,j):continue
 for t,A in zip(T,target(i,j)):t.value=A
 try: pr.solve(solver='CLARABEL')
 except cp.error.SolverError: pr.solve(solver='SCS',eps=1e-7,max_iters=100000)
 assert v.value is not None,(i,j,pr.status)
 value=v.value
 data=[]
 for m,Z in patterns:
  M=max(0,round(float(m.value)*1e9))
  if M<2000:data.append([0]);continue
  S=Slist[len(data)]
  blocks=[Z[k].value/float(m.value)/S.count(k) for k in S[:2]]
  data.append([M,*[pack(A) for A in blocks]])
 answer[f'{i},{j}']=[round(value*1e7),data]
 if len(answer)%20==0:print(len(answer),value,flush=True)
import gzip
out=dict(frame=[[str(x) for x in r] for r in G],projectors=[np.rint(z*1e12).astype(int).tolist() for z in projs],nodes=answer)
(p/'five_cell_nodes.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
print('range',min(z[0] for z in answer.values()),max(z[0] for z in answer.values()),flush=True)
