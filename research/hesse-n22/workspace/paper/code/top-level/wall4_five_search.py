import numpy as np,cvxpy as cp,json,itertools,sys
from pathlib import Path
rng=np.random.default_rng(927431)
n=5;I=np.eye(3);v=cp.Variable();par=[cp.Parameter((3,3),hermitian=True) for _ in range(5)]
E=[cp.Parameter((3,3),hermitian=True) for _ in range(5)]
cs=[];out=[0]*5
for S in itertools.combinations_with_replacement(range(5),3):
 m=cp.Variable(nonneg=True);Z=[]
 for j in set(S):
  A=cp.Variable((3,3),hermitian=True);cs+=[A>>0,cp.real(cp.trace(A))==S.count(j)*m];out[j]+=A;Z.append(A)
 cs.append(sum(Z)==m*I)
cs += [out[j]==par[j]+v*E[j] for j in range(5)]
pr=cp.Problem(cp.Maximize(v),cs);om=np.exp(2j*np.pi/3)
tet=np.array([[1/np.sqrt(2),0,0]]+[[1/np.sqrt(6),om**j/np.sqrt(3),0] for j in range(3)]+[[0,0,1]],complex)
best=1; records=[];center=tet
for it in range(65):
 if it==0:f=tet
 elif it<19:f=np.linalg.qr(rng.normal(size=(5,3))+1j*rng.normal(size=(5,3)))[0]
 else:
  radius=[.30,.12,.05,.015,.003][(it-19)%5]
  noise=rng.normal(size=(5,3))+1j*rng.normal(size=(5,3))
  f=np.linalg.qr(center+radius*noise)[0]
 effects=[np.outer(r,r.conj()) for r in f]
 for j,A in enumerate(effects):
  par[j].value=A.trace().real/3*I;E[j].value=A-par[j].value
 val=pr.solve(solver='CLARABEL')
 if val<best:best=val;center=f.copy()
 records.append(dict(i=it,visibility=val,frame=np.stack((f.real,f.imag),axis=-1).tolist()))
 if it%10==0:print(it,val,best,flush=True)
 Path('try/wall4_five_search.json').write_text(json.dumps(records))
