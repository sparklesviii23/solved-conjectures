"""Continuous qutrit planted support, smoothed for frame proposals only."""
from search import *
from scipy.optimize import minimize
from scipy.special import logsumexp
def witness(f,stages=2):
 n=len(f);d=3;t=np.sum(abs(f)**2,1);E=f[:,:,None]*f[:,None,:].conj();P=E/t[:,None,None];white=t[:,None,None]*np.eye(3)/3
 I=np.eye(9);A=unpack(I,3);D=(np.einsum('nij,kji->nk',E-white,A)).real;dr=np.einsum('nij,kji->nk',white,A).real
 C=np.array([np.linalg.svd(a.conj()[None,:])[2][1:].conj().T for a in f]);z=C[:,None].conj().transpose(0,1,3,2)@A@C[:,None]
 b=np.stack([z[:,:,0,1].real,z[:,:,0,1].imag,(z[:,:,0,0]-z[:,:,1,1]).real/2],axis=1)
 tr=z.trace(axis1=2,axis2=3).real/2;pv=np.einsum('nij,kji->nk',P,A).real
 j,k=np.array(list(itertools.combinations_with_replacement(range(n),2))).T
 def calc(x,T,final=False):
    W=x.reshape(n,9);W=W+(1-np.sum(D*W))*D/(D*D).sum()
    v=pv@W.T;mx=v.max(1);y=tr@W.T
    delta=np.einsum('iml,al->ima',b,W[j]-W[k]);h=np.sqrt(np.sum(delta**2,axis=1)+T*T);s=y[:,j]+y[:,k]+h
    if final:return (mx+s.max(1)).max()-np.sum(dr*W),np.einsum('nk,kij->nij',W,A)
    pw=np.exp((v-mx[:,None])/T);ss=pw.sum(1);pw/=ss[:,None]
    g=s+(mx+T*np.log(ss))[:,None];mm=g.max();weights=np.exp((g-mm)/T);sm=weights.sum();weights/=sm
    grad=(pw*weights.sum(1)[:,None]).T@pv-dr
    dv=np.einsum('ia,ima,iml->al',weights,delta/h[:,None,:],b,optimize=True);dt=weights.T@tr
    np.add.at(grad,j,dt+dv);np.add.at(grad,k,dt-dv)
    return mm+T*np.log(sm)-np.sum(dr*W),(grad-(grad*D).sum()*D/(D*D).sum()).ravel()
 x=pack(P)*np.r_[np.ones(3),2*np.ones(6)];x=x.ravel()/2
 for T,steps in [(.004,35),(.0004,55),(.00004,80)][:stages]:
    ans=minimize(calc,x,args=(T,),method='L-BFGS-B',jac=True,options=dict(maxiter=steps,ftol=1e-12));x=ans.x
 return calc(x,1e-12,True)
def run():
 rng=np.random.default_rng(48113)
 for n in [9,8,7,6]:
    ht=frame('hesse',3,0,0);base=ht[:n];ev,V=np.linalg.eigh(base.conj().T@base);base=base@(V*ev**-.5)@V.conj().T
    best,_=witness(base);parent=base
    for k in range(160):
        if k%40==0:parent=base;local=witness(base)[0]
        Z=parent+(.16,.07,.025,.009,.003)[k%5]*(rng.normal(size=parent.shape)+1j*rng.normal(size=parent.shape))/np.sqrt(n)
        ev,V=np.linalg.eigh(Z.conj().T@Z);Z=Z@(V*ev**-.5)@V.conj().T
        v,W=witness(Z)
        if v<local or k%40==0:local=v;parent=Z
        if v<best:
            best=v;print(n,k,best,flush=True)
            if best<.68118:
                np.save(root/'walk-purebad.npy',Z);(root/'purebad-w.json').write_text(json.dumps(packc(W)))
if __name__=='__main__':run()
