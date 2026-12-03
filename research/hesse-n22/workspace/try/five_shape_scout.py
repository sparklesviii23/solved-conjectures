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

records=[]
for k in range(97):
    if k==0:
        raw=np.array([[1,0,0],[0,1,0],[0,0,1],[1,0,1],[1j,0,1],[0,1,1]],complex)
        f=np.linalg.qr(raw)[0]
    elif k<=32:
        f=np.linalg.qr(rng.normal(size=(6,3))+1j*rng.normal(size=(6,3)))[0]
    elif k<=64:
        q=np.linalg.qr(rng.normal(size=(4,2))+1j*rng.normal(size=(4,2)))[0]
        f=np.zeros((5,3),complex);f[:4,:2]=q;f[4,2]=1
    else:
        f=np.linalg.qr(rng.normal(size=(5,3))+1j*rng.normal(size=(5,3)))[0]
    ef=[np.outer(a,a.conj()) for a in f]
    if len(f)==6:ef=[ef[0]+ef[1]]+ef[2:]
    for j,A in enumerate(ef):
        par[j].value=A.trace().real/3*I
        E[j].value=A-par[j].value
    try: val=pr.solve(solver='CLARABEL')
    except cp.error.SolverError: val=pr.solve(solver='SCS',eps=1e-6)
    records.append(dict(i=k,group='mixed' if k<33 else 'flag' if k<65 else 'core',visibility=val,rows=np.stack([f.real,f.imag],axis=-1).tolist()))
Path('try/five_shape_scout.json').write_text(json.dumps(records))
for g in ['mixed','flag','core']:
    print(g,min(r['visibility'] for r in records if r['group']==g))
