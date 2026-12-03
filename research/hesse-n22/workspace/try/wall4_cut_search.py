import numpy as np
from scipy.optimize import linprog,minimize
from pathlib import Path
import ast,json,itertools
rng=np.random.default_rng(8951)
existing=ast.literal_eval(next(l.split('=',1)[1] for l in Path('try/verify_global.py').read_text().splitlines() if l.startswith('upper_tests=')))[3]
def mats(t,raw,sg):
 raw=np.atleast_2d(raw);N=len(raw);t=np.broadcast_to(t,(N,));sg=np.broadcast_to(sg,(N,));v=raw/np.linalg.norm(raw,axis=1)[:,None];p=v*v
 T=np.stack((1+t,1-t,0*t),axis=1);V=T*T-T;q=t*t;z=(T*p).sum(1)
 D=np.zeros((N,6,3,3))
 for i in range(3):
  y,l,g=p[:,i],T[:,i],V[:,i]
  D[:,:,i,i]=np.stack((z+q-1,(V*p).sum(1)/2-1/9,(2*y-l)/3,(2*g-2*y*l-(4*q-2*z)/3)/3,
     (2*q*y-z*l/2-(2*q-z)/3)/3,(l*l*y-((1-q)*p[:,1-i] if i<2 else 0)-2*g*y)/3),axis=1)
 for i,j in itertools.combinations(range(3),2):
  e=(1-q) if (i,j)==(0,1) else 0*q
  terms=np.stack((0*q,0*q,2+0*q,-T[:,i]-T[:,j],2*q+e*(1+sg)/2,T[:,i]*T[:,j]-V[:,i]-V[:,j]-sg*e),axis=1)*((v[:,i]*v[:,j])/3)[:,None]
  D[:,:,i,j]=D[:,:,j,i]=terms
 return D
tests=[[x*5000,ray,sign,y] for x,ray,sign,y in existing]
def row(test):
 t,ray,sg,y=test; y=np.array(y)/np.linalg.norm(y)
 return np.einsum('i,cij,j->c',y,mats(t/100000,ray,sg)[0],y)
C=[row(t) for t in tests];obj=np.array([0,0,2/3,-4/9,2/9,0]);best=None
for iteration in range(20):
 lp=linprog(-obj,A_ub=-np.array(C),b_ub=np.ones(len(C))/3,bounds=[(None,None)]*6)
 x=lp.x
 active=np.flatnonzero(lp.ineqlin.marginals<-1e-8)
 if len(active)==6:best=dict(tests=[tests[i] for i in active],outer=-lp.fun)
 def one(z,sg,vec=False):
  t,a,b=z;ray=[np.cos(a),np.sin(a)*np.cos(b),np.sin(a)*np.sin(b)]
  D=mats(t,ray,sg)[0];eig,V=np.linalg.eigh(np.einsum('c,cij->ij',x,D))
  return (ray,V[:,0]) if vec else eig[0]
 for sg in (-1,1):
  starts=np.column_stack((rng.random(300),rng.random((300,2))*np.pi/2));starts[:30,0]=rng.integers(2,size=30)
  vals=np.array([one(z,sg) for z in starts])
  for idx in np.argsort(vals)[:6]:
   z=minimize(one,starts[idx],args=(sg,),bounds=[(0,1),(0,np.pi/2),(0,np.pi/2)],method='L-BFGS-B').x
   ray,y=one(z,sg,True)
   test=[round(z[0]*100000),np.rint(np.array(ray)*10**6).astype(int).tolist(),sg,np.rint(y*10**6).astype(int).tolist()]
   if test not in tests:tests.append(test);C.append(row(test))
 if iteration%5==0:print(iteration,-lp.fun,flush=True)
Path('try/wall4_cuts.json').write_text(json.dumps(best,indent=2))
