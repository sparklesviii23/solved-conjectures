"""A finite sequence of analytic matrix-weighted corrections, floating-point diagnostic."""
import json,gzip
from pathlib import Path
import numpy as np
from transport import Transport,BASIS,coordinates,matrices,here

def run_frame(R,eta=.15,limit=8,probe_two=False):
    e=Transport(R);t=e.triples
    u,_,v=np.linalg.svd(e.rays.transpose(0,2,1))
    z=(u@v).transpose(0,2,1)
    polar=z[..., :,None]*z[...,None,:].conj()
    Q=(1-eta)*polar+eta*np.eye(3)/3
    min_raw=[];steps=[]
    for step in range(limit):
        eig,V=np.linalg.eigh(Q)
        g=(V/eig[...,None,:])@V.swapaxes(-1,-2).conj()
        hessian=np.einsum('tijb,abc->tiajc',g,BASIS,optimize=True)@g[:,:,None]
        K=np.linalg.inv(np.einsum('tiajk,bkj->tiab',hessian,BASIS,optimize=True).real)
        S=np.linalg.inv(K.sum(axis=1))
        C=-(K[:,:,None]@S[:,None,None]@K[:,None,:])
        for i in range(3):C[:,i,i]+=K[:,i]
        L=np.zeros((9,9,8,8))
        for i in range(3):
            for j in range(3):np.add.at(L,(t[:,i],t[:,j]),e.m[:,None,None]*C[:,i,j])
        gL=L.transpose(0,2,1,3).reshape(72,72)
        init=np.zeros((9,8))
        for j in range(3):np.add.at(init,t[:,j],e.m[:,None]*coordinates(Q[:,j]))
        Y=np.zeros((9,8))
        Y[:8]=np.linalg.solve(gL[:64,:64],(.75*coordinates(e.P)-init)[:8].ravel()).reshape(8,8)
        H=matrices(np.einsum('tijab,tjb->tia',C,Y[t]))
        X=Q+H
        slack=float(np.linalg.eigvalsh(X).min());min_raw.append(slack)
        if slack>1e-9 and (not probe_two or step>0):
            check=np.zeros((9,8))
            for j in range(3):np.add.at(check,t[:,j],e.m[:,None]*coordinates(X[:,j]))
            assert np.max(abs(check-.75*coordinates(e.P)))<1e-7
            assert np.max(abs(X.sum(axis=1)-np.eye(3)))<1e-7
            return min_raw,steps
        rootinv=(V/np.sqrt(eig[...,None,:]))@V.swapaxes(-1,-2).conj()
        ratio=-np.linalg.eigvalsh(rootinv@H@rootinv).min()
        s=.75/max(1.,ratio)
        steps.append(float(s))
        Q+=s*H
    return min_raw,steps

def run():
    records=[];counts={}
    for kind in ('scout','descent'):
        with gzip.open(here.parent/'search'/f'{kind}.jsonl.gz','rt') as lines:
            for line in lines:
                item=json.loads(line)
                z=np.array(item['rays']);R=z[...,0]+1j*z[...,1]
                seq,steps=run_frame(R)
                key=len(steps)+1 if seq[-1]>0 else 'failed'
                counts[key]=counts.get(key,0)+1
                records.append(dict(kind=kind,name=item['name'],slacks=seq,steps=steps))
    (here/'damped-scout.json.gz').write_bytes(gzip.compress(json.dumps(records,separators=(',',':')).encode(),mtime=0))
    print(counts,min(z['slacks'][-1] for z in records))
if __name__=='__main__':run()
