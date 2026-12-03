import sys,json,math
import numpy as np,itertools
from scipy.optimize import linprog
from scipy.linalg import null_space
from pathlib import Path
out=Path(__file__).resolve().parent
f=np.load(out.parent/'qutrit-whole-frame-budget/cases.npz'); name='support/'+sys.argv[1]; i=list(f['names']).index(name)
c,r,y=[f[f'{i}{s}'] for s in 'cRY']; n=len(c); eye=np.eye(3); q=[null_space(v.conj()[None]) for v in r]
trip=list(itertools.combinations(range(n),3)); rng=np.random.default_rng(42)
vectors=[]; coeff=[]; weights=[]
for t in trip:
 mass=c[list(t)].prod()*abs(np.linalg.det(r[list(t)]))**2
 weights.append(mass); choices=[]; dirs=[]
 for k in range(3):
  a,b,d=t[k],t[(k+1)%3],t[(k+2)%3]
  for h in range(54):
   v=(r[b] if h==0 else r[d] if h==1 else rng.integers(-8,9,3)+1j*rng.integers(-8,9,3))
   if h>=50:
    U=q[a]; diff=(eye-np.outer(r[b],r[b].conj()))-(eye-np.outer(r[d],r[d].conj()))
    if h in (51,53):diff=y[b]-y[d]
    v=U@np.linalg.eigh(U.conj().T@diff@U)[1][:,int(h>=52)]
   u=q[a]@(q[a].conj().T@v)
   if np.linalg.norm(u)<1e-8: v=q[a][:,0];u=v
   u=u/np.linalg.norm(u); B=np.outer(u,u.conj());D=q[a]@q[a].conj().T-B
   vals=np.zeros((n,2,2),complex)
   for label,M in [(b,B),(d,D)]: vals[label]=mass/c[label]*q[label].conj().T@M@q[label]
   choices.append(vals); dirs.append(v)
 u,_,vh=np.linalg.svd(r[list(t)].T); U=u@vh
 vals=np.zeros((n,2,2),complex)
 for j,label in enumerate(t):
  v=q[label].conj().T@U[:,j];vals[label]=mass/c[label]*np.outer(v,v.conj())
 choices.append(vals);dirs.append(np.zeros(3,complex))
 coeff.append(choices);vectors.append(dirs)
A=np.array(coeff); nt,h=A.shape[:2]; eq=np.kron(np.eye(nt),np.ones(h));eq=np.c_[eq,np.zeros(nt)]
cuts=[]
def cut(k,v):
 row=np.einsum('i,thij,j->th',v.conj(),A[:,:,k],v).real
 cuts.append(np.r_[row.ravel(),-1])
for k in range(n):
 for v in np.eye(2):cut(k,v)
for z in range(40):
 sol=linprog(np.r_[np.zeros(nt*h),1],A_ub=np.array(cuts),b_ub=np.zeros(len(cuts)),A_eq=eq,b_eq=np.ones(nt),bounds=(0,None))
 assert sol.success
 w=np.maximum(sol.x[:-1].reshape(nt,h),0);w/=w.sum(1)[:,None]
 ev,V=np.linalg.eigh(np.einsum('th,thnij->nij',w,A))
 if ev.max()<1/12-.0001 or ev.max()-sol.fun<1e-7:break
 for k in range(n):cut(k,V[k,:,-1])
print(n,nt,sol.fun,ev.max(),z)
def pair(v):return np.stack((v.real,v.imag),axis=-1).tolist()
rows=[]
for j,t in enumerate(itertools.combinations(range(len(r)),3)):
 u,_,vh=np.linalg.svd(r[list(t)].T)
 rows.append([[int(k),float(weight),pair(u@vh if k==162 else vectors[j][k])] for k,weight in enumerate(w[j]) if weight>0])
(out/(sys.argv[1]+'.json')).write_text(json.dumps(dict(name=name,bound=str((math.ceil(ev.max()*10000)+1)/10000),c=f[f'{i}c'].tolist(),r=pair(r),rows=rows)))
