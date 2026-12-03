"""Positivity-aware one-step transport. All printed margins are exploratory."""
from pathlib import Path
import sys,json
import numpy as np
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'search'))
sys.path.insert(0,str(here.parent/'explicit'))
from partition_sdp import BASIS,coordinates,matrices
from screen_transport import Transport,fixtures

def proposed(R,eta,power,return_details=False):
    e=Transport(R);t=e.triples
    u,_,v=np.linalg.svd(e.rays.transpose(0,2,1))
    z=(u@v).transpose(0,2,1)
    P=z[..., :,None]*z[...,None,:].conj()
    Q=(1-eta)*P+eta*np.eye(3)/3
    low=(eta/3)**(-power); high=(1-2*eta/3)**(-power)
    g=low*np.eye(3)+(high-low)*P
    hessian=np.einsum('tijb,abc->tiajc',g,BASIS,optimize=True)@g[:,:,None]
    H=np.einsum('tiajk,bkj->tiab',hessian,BASIS,optimize=True).real
    K=np.linalg.inv(H)
    S=np.linalg.inv(K.sum(axis=1))
    C=-(K[:,:,None]@S[:,None,None]@K[:,None,:])
    for i in range(3):C[:,i,i]+=K[:,i]
    L=np.zeros((9,9,8,8))
    for i in range(3):
        for j in range(3):
            np.add.at(L,(t[:,i],t[:,j]),e.m[:,None,None]*C[:,i,j])
    glob=L.transpose(0,2,1,3).reshape(72,72)
    init=np.zeros((9,8))
    for j in range(3):np.add.at(init,t[:,j],e.m[:,None]*coordinates(Q[:,j]))
    Y=np.zeros((9,8))
    Y[:8]=np.linalg.solve(glob[:64,:64],(.75*coordinates(e.P)-init)[:8].ravel()).reshape(8,8)
    out=Q+matrices(np.einsum('tijab,tjb->tia',C,Y[t]))
    check=np.zeros((9,8))
    for j in range(3):np.add.at(check,t[:,j],e.m[:,None]*coordinates(out[:,j]))
    assert np.max(abs(check-.75*coordinates(e.P)))<1e-7 and np.max(abs(out.sum(axis=1)-np.eye(3)))<1e-8
    if return_details:
        return out, matrices(Y)
    return float(np.linalg.eigvalsh(out).min())

def run():
    results=[]
    for name,R in fixtures():
        scores=[]
        for eta in (.035,.06,.10,.15,.2,.3):
            for power in (0,.5,1):
                scores.append([proposed(R,eta,power),eta,power])
        results.append({'frame':name,'scores':scores})
        print(name,max(scores),flush=True)
    (here/'panel.json').write_text(json.dumps(results))
if __name__=='__main__':run()
