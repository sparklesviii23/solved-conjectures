"""Find strict separation for each triple and one shared seven-ray polar mixture."""
from triple import *
from itertools import combinations
import cvxpy as cp,json
z=np.load('scan.npz'); k,i=0,49
r=z['r'][k,i];d=10000;r=np.rint(r.real*d)+1j*np.rint(r.imag*d)
pack=lambda a: [np.rint(a.real).astype(int).tolist(),np.rint(a.imag).astype(int).tolist()]
out=dict(r=pack(r),weights=np.rint(z['w'][k,i]*100000).astype(int).tolist(),dual=[],bases=[])
r/=np.linalg.norm(r,axis=1)[:,None];P=r[:,:,None]*r[:,None,:].conj();Q=I-P
T=list(combinations(range(7),3));effects=np.zeros((7,35,3,3),complex)
for h,t in enumerate(T):
    Y=[cp.Variable((3,3),hermitian=True) for _ in t];A=cp.Variable((3,3),hermitian=True);b=cp.Variable(3)
    cons=[cp.trace(A)==0,sum(cp.real(cp.trace(Q[j]@y@Q[j])) for j,y in zip(t,Y))==1]
    for j,y,bb in zip(t,Y,b):cons.extend([y>>0,Q[j]@y@Q[j]+bb*I-A>>0])
    prob=cp.Problem(cp.Maximize(-cp.sum(b)),cons);prob.solve(solver='CLARABEL')
    assert prob.value>1/12+.0001,prob.value
    out['dual'].append(dict(y=[pack(y.value*1e7) for y in Y],A=pack(A.value*1e7),b=np.ceil(b.value*1e7+100).astype(int).tolist()))
    u,_,v=np.linalg.svd(r[list(t)].T);B=u@v;out['bases'].append(pack(B*1e7))
    for l,j in enumerate(t):effects[j,h]=np.outer(B[:,l],B[:,l].conj())
w=cp.Variable(35,nonneg=True);gap=cp.Variable();cons=[cp.sum(w)==1]
for j in range(7):
    E=sum(w[h]*effects[j,h] for h in range(35))
    cons.append(cp.real(cp.trace(E))*I/12-Q[j]@E@Q[j]-gap*I>>0)
cp.Problem(cp.Maximize(gap),cons).solve(solver='CLARABEL')
out['mass']=np.rint(w.value*1e7).astype(int).tolist()
print('float gap',gap.value,'equal weight conditioning',np.linalg.cond(r.conj().T@r))
print('pair overlaps range',abs(r@r.conj().T)[np.triu_indices(7,1)].min(),abs(r@r.conj().T)[np.triu_indices(7,1)].max())
open('survivor.json','w').write(json.dumps(out))
w=cp.Variable(7,nonneg=True);m=cp.Variable();g=cp.Variable()
S=sum(w[j]*P[j] for j in range(7))
cp.Problem(cp.Maximize(g),[cp.sum(w)==1,S-m*I>>0,2*m*I-S-g*I>>0]).solve(solver='CLARABEL')
out['weights']=np.rint(w.value*1e7).astype(int).tolist();out['m']=int((m.value-g.value/4)*1e7)
print('condition gap',g.value)
open('survivor.json','w').write(json.dumps(out))
