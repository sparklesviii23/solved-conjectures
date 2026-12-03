import itertools as it
import numpy as np
from scipy.optimize import minimize
from pathlib import Path
import json
om=np.exp(2j*np.pi/3); X=np.roll(np.eye(3),1,axis=0); Z=np.diag([1,om,om**2])
f=np.array([0,1,-1])/np.sqrt(2)
a=.68; b=.19631
Ps=[]
for z,x in it.product(range(3),repeat=2):
    w=np.linalg.matrix_power(X,x)@np.linalg.matrix_power(Z,z)@f
    M=np.zeros((4,4),complex); M[:3,:3]=np.outer(w,w.conj())-a*np.eye(3);M[3,3]=-b
    Ps.append(M)
Ps+=[np.zeros((4,4),complex)]
HP=[(z,x) for z,x in it.product(range(3), repeat=2)]
maps=[]
for A in it.product(range(3),repeat=4):
    if (A[0]*A[3]-A[1]*A[2])%3!=1: continue
    for s,t in HP:maps.append(tuple(((A[0]*z+A[1]*x+s)%3)*3+(A[2]*z+A[3]*x+t)%3 for z,x in HP)+(9,))
orbit={}
for ix in it.combinations_with_replacement(range(10),4):
    rep=min(tuple(sorted(p[i] for i in ix)) for p in maps)
    orbit.setdefault(rep,[]).append(ix)
def mat(t):
    a,b,c,d,e,f,g,h,i,j=t[:10]
    return np.array([[a,d+1j*e,f+1j*g,0],[d-1j*e,b,h+1j*i,0],[f-1j*g,h-1j*i,c,0],[0,0,0,j]])
def cert(ix):
    ix,r=np.unique(ix,return_counts=True)
    Ms=np.array([Ps[i] for i in ix]);k=len(ix)
    def con(t):return np.linalg.eigvalsh(mat(t)[None,:,:]+np.eye(4)[None,:,:]*np.r_[t[10:],0][:,None,None]-Ms).ravel()
    def obj(t):return sum(t[:3])+t[9]+np.dot(r[:-1],t[10:])
    t=minimize(obj,np.array([1.,1,1,0,0,0,0,0,0,1]+[0]*(k-1)),method='SLSQP',
               constraints={'type':'ineq','fun':con},options={'ftol':3e-12,'maxiter':550}).x
    x=np.round(1e7*t).astype(int);x[[0,1,2,9]]+=max(100,100+int(np.ceil(1e7*max(0,-min(con(x/1e7))))))
    return obj(x/1e7),x.tolist()
out=[]
for rep,rows in orbit.items():
    obj,x=cert(rep);out.append([rep,obj,x])
    print(rep,len(rows),obj,flush=True)
print("max",max(x[1] for x in out))
for v in [.78233,.784,.7855]:
    print(v,(3+9*v)/4-a*(9+3*v)/4-b*3*(1-v)/4)
Path('physics25-new/15_hesse_rank_dual_seeds.json').write_text(json.dumps(out,indent=1)+'\n')
