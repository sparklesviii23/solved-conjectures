"""Separate exploratory receiver benchmark: held-back gain-leakage condition."""
import csv
import numpy as np
from scipy.stats import chi2
from receiver import Model, SID, N, V, synth, receiver, one_scene, P

rng=np.random.default_rng(538124)
off=rng.uniform(-.16,.16,(12000,2))
err=receiver(synth(off,rng))-off
C=(err.T@err)/len(err)
t=SID*(np.arange(N)+rng.random(N))
md=Model(t,'standard')
q=md.f(V)
true_g=np.sqrt(np.mean(q*q))/.2
training=np.tile(np.array([-.15,.15]),48)
rows=[]
for i in [4,7]:
 for _ in range(60):
    g=true_g if i==7 else 0
    train=np.empty((len(training),2,2))
    train[:,:,0]=training[:,None]
    train[:,:,1]=training[:,None]*np.array([1+g,1-g])
    estimates=receiver(synth(train,rng))
    transfer=np.sum(training[:,None]*estimates[:,:,1],axis=0)/(training@training)
    held=receiver(synth(one_scene(i,q,t,rng),rng))
    coeffs=np.column_stack([np.ones(2),-1/transfer])
    sig2=np.einsum('ij,jk,ik->',coeffs,C,coeffs)
    after=np.sum(held*coeffs,axis=-1)
    d=md.project(after[:,0]-after[:,1])
    a=d@q/(q@q)
    r=np.sum((d-a*q)**2)/sig2
    ok=.85<=a<=1.15 and a*np.linalg.norm(q)/np.sqrt(sig2)>=3 and r<=chi2.ppf(.995,N-md.Q.shape[1]-1)
    rows.append([i,bool(ok),a,*transfer])
with P.joinpath('gain-training-results.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['condition_id','accepted','amplitude','transfer_A','transfer_B']);w.writerows(rows)
for i in [4,7]:
 x=np.array([r[1:] for r in rows if r[0]==i])
 print(i,'pass',int(x[:,0].sum()),'of',len(x),'median amplitude and gains',np.median(x[:,1:],axis=0))
