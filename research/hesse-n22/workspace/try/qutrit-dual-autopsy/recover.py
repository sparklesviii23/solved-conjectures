"""Recover dual multipliers before both scaling and null-space elimination."""
import numpy as np
from scipy import linalg as la
import gzip,json,os
ids={}
def record(wt):
    old=wt.assemble
    def capture(seq):
        Z=old(seq)
        ids[id(Z[0])]=Z[-1]
        return Z
    wt.assemble=capture
def dd(y):
    return float(np.max(np.abs(y),initial=0))
def write(path,info):
    s=json.dumps(info,default=lambda v:v.item(),separators=(',',':'),allow_nan=False)
    with open(path,'wb') as f:f.write(gzip.compress(s.encode(),mtime=0))
def export(problem,blocks,witness,D,it,z,x):
    tag=os.environ.get('SAVE','dual')
    data={'iteration':it,'estimate':z[-1],'tag':tag,'layers':[]}
    np.savez(tag+'-duals.npz',z=z,**{'y'+str(i):y for i,y in enumerate(witness)})
    full=np.zeros_like(z)
    full[-1]=1.
    for b,y in zip(blocks,witness):
        ix,take,drop,d=b.indices
        A=b.P[0]
        full+=A[ix[take]].T@(d[take]*y[:-1])
    mu,res,r,s=la.lstsq(D.T,full,cond=1.e-10)
    print("equality elimination",D.shape,"rank",r,"max discrepancy",dd(full-D.T@mu),flush=True)
    total=np.zeros_like(z);unscaled=0.
    for P,b,y in zip(problem,blocks,witness):
        A,B,sizes,names,sc,trace,_=P
        ix,take,drop,d=b.indices
        val=np.zeros(len(A));k=len(drop);u=mu[:k];mu=mu[k:]
        val[ix[drop]]=d[drop]*u
        val[ix[take]]=d[take]*(-y[:-1]-b.return_d@u)
        total+=A.T@val
        M=B.T@val
        eta=-y[-1]*b.b[-1]/100
        assert dd(M+eta*trace+(b.A.T@y)[:-1])<1.e-5
        a=0
        specs=[]
        for i,n in enumerate(sizes):
            h=n*(n+1)//2
            q,p=np.tril_indices(n)
            T=np.zeros((n,n));T[q,p]=T[p,q]=M[a:a+h]*sc[a:a+h]
            w=np.linalg.eigvalsh(T)
            specs.append([int(i),int(n),float(w.min()),float(w.max()),int(sum(w>1.e-7))])
            a+=h
        assert a==len(M)
        name=str(len(problem)+2-len(data['layers']))
        worst=min(t[2] for t in specs)
        print('layer',name,'trace price',eta,'min eigenvalue',worst,'rows',len(val),'basis',len(ix),'multipliers',dd(val),flush=True)
        unscaled+=eta
        data['layers'].append(dict(n=int(name),eta=eta,worst=worst,
           moments=[[q,z] for q,z in zip(ids[id(A)],val)],basis=ix.tolist(),spectra=specs))
    total[-1]-=1
    print('dual objective limit',100*unscaled,'free residual max',dd(total),'l1',np.linalg.norm(total,1),flush=True)
    data['residual']=dd(total)
    data['objective']=100*unscaled
    write(tag+'.json.gz',data)
