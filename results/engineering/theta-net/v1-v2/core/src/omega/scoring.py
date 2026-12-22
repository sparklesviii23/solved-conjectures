# (c) 2026 Vlad-Andrei Pomirleanu
"""Frozen scoring functions. Vlad-Andrei Pomirleanu."""
import numpy as np

def dmat(x):
 x=np.asarray(x,np.float64)
 return np.linalg.norm(x[:,None]-x[None],axis=-1)

def score(task,x,e):
 assert np.isfinite(x).all()
 y=e['X'].astype(float)
 x=x.astype(float)
 n=len(x)
 d,a=dmat(x),dmat(y)
 if task=='D':
  rel=lambda p:float(np.linalg.norm(d**p-a**p)/np.linalg.norm(a**p))
  return dict(dist=rel(1),sq=rel(2))
 x-=x.mean(0)
 y-=y.mean(0)
 u,s,vt=np.linalg.svd(x.T@y)
 if task!='A' and np.linalg.det(u@vt)<0:u[:,-1]*=-1
 r=np.linalg.norm(x@u@vt-y,axis=1)
 ans=dict(rmsd=float(np.sqrt((r*r).mean())))
 diff=np.abs(d-a)
 if task=='R2':
  i,j=e['chords'].T
  nb=np.triu(np.ones((n,n),bool),1)
  nb[i,j]=nb[j,i]=False
  ans.update(mae=diff[np.triu_indices(n,1)].mean(),bond=diff[i,j].mean(),overlap=(d[nb]<1).mean())
  return ans
 ix=(a<15)&~np.eye(n,dtype=bool)
 ans['agreement']=np.mean([(diff[ix]<q).mean() for q in (.5,1,2,4)])
 ans['overlap']=(d[np.triu_indices(n,2)]<(1 if task=='A' else 3)).mean()
 if task=='A':
  centers=[(i+j)//2 for i,j in e['segs']]
  ans['contacts']=np.mean([d[centers[i],centers[j]]<8 for i,j in e['contacts']])
 else:
  far=np.triu(a<8,12)
  ans['hits']=int((d[far]<8).sum())
  ans['pairs']=int(far.sum())
  ans['tm']=np.mean(1/(1+(r/max(.5,1.24*np.cbrt(n-15)-1.8))**2))
 return ans
