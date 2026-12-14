"""Floating reconstruction, example export and rotation-cost checks."""
import numpy as np,json
from sweepmix import frames
import csv
v=.79313;V=.79845220447136;b=(1-V)/(3*V)
u=1-v/V;s=u/(3*v)
ids=np.unique(np.loadtxt('../qutrit-far-sweep/failed_means.csv',delimiter=',')[:,0]).astype(int)
def ints(Y):
    return np.rint(1.e9*np.stack([Y.real,Y.imag],-1)).astype(np.int64).tolist()
def test(X,p,f,x):
    E=X[:,:,None]*X.conj()[:,None,:];H=np.eye(3)-np.outer(f,f.conj())
    F=np.eye(3)-H
    Z=H@E@H+F@E@F
    h=x*(abs(X@H.T)**2).sum(1)
    cap=np.minimum(s,np.sqrt(h.clip(0)))
    delta=np.minimum(1,((h/s-s)/(1+2*b)).clip(0))
    M=v*(E-Z+delta[:,None,None]*(Z+b*np.eye(3))+cap[:,None,None]*np.eye(3))
    L=np.linalg.eigvalsh(M);norm=L[:,-1]
    assert L.min()>-1.e-10,(i,L.min(),x,h,delta,cap)
    assert (norm-v*(s/2+2*h/s)).max()<1.e-9
    mass=3*p@norm
    if p@h<1.96e-6:assert mass<=u+1.e-10
    G=Z*(1-delta)[:,None,None]
    dummy=np.eye(3)-3*np.einsum('n,nij->ij',p,G)
    assert np.linalg.eigvalsh(dummy).min()>-1.e-9
    rem=u/3-v*cap
    assert rem.min()>-1.e-10
    sim=v*(G+b*(1-delta)[:,None,None]*np.eye(3))+M+rem[:,None,None]*np.eye(3)
    assert abs(sim-v*E-(1-v)/3*np.eye(3)).max()<1.e-10
    return mass
out=[];records=[]
for i,(n,kind,X,p) in enumerate(frames(300)):
    Q=abs(X@X.conj().T)**2
    W=((p**.5)[:,None]*(Q-1/3))*(p**.5);l,U=np.linalg.eigh(W)
    r,Y=np.linalg.eigh(X.T@((U[:,-1]*p**.5)[:,None]*X.conj()))
    f=Y[:,np.argmax(abs(r))];x=abs(X.conj()@f)**2
    mass=test(X,p,f,x)
    e=p@(x*(1-x))
    nu=p@(Q*Q)@p-1/6
    if i in ids:
        out.append(dict(id=i,z=ints(X*np.sqrt(3*p[:,None])),f=ints(f)))
        print(i,kind,'nu %.6f leakage %.10f'%(nu,e),'binary mass %.7f'%mass)
    records.append((e,nu,l[-1],mass))
Z=np.array(records)
assert np.all((Z[:,2]<.333137)|(Z[:,1]>=.100582)|(Z[:,0]<.00013169))
print('6300 frames, binary budget',u,'primal by mean',sum(Z[:,0]<=.00000196),'primal directly',sum(Z[:,3]<=u))
print('by covariance cutoff',sum(Z[:,2]>=.333137),'by contact leakage',sum(Z[:,0]<=.00013169),'contact leakage or nu',sum((Z[:,0]<=.00013169)|(Z[:,1]>=.100582)))
json.dump(out,open('frames.json','w'),separators=(',',':'))
