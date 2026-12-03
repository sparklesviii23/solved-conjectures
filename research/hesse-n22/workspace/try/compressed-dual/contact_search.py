"""Convex cost search with exact-contact parametrization and labeled support cuts."""
from pathlib import Path
import sys,os
sys.dont_write_bytecode=True
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['VECLIB_MAXIMUM_THREADS']='1'
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'planted-hybrid'))
from search import readframe
import numpy as np,cvxpy as cp,itertools,json
from scipy.linalg import null_space

def features(f,scheme):
    n,d=f.shape;c=np.sum(abs(f)**2,axis=1);r=f/np.sqrt(c[:,None]);S=np.array(list(itertools.combinations(range(n),d)));T=f[S].transpose(0,2,1);U,e,V=np.linalg.svd(T);mass=np.prod(e,axis=1)**2
    keep=e[:,-1]>1e-9
    U=(U@V)[keep];mass=mass[keep];G=U.transpose(0,2,1)[:,:,:,None]*U.transpose(0,2,1)[:,:,None,:].conj()
    return c,r,S[keep],mass,G
def run(key,vis,scheme='free',steps=28,f=None):
    if f is None:f=readframe(key)
    n,d=f.shape;t=(1-vis)/d;c,r,sets,mass,G=features(f,scheme);E=f[:,:,None]*f[:,None,:].conj();P=E/c[:,None,None];x=abs(r.conj()@r.T)**2
    C=[null_space(v.conj()[None,:]) for v in r];X=[cp.Variable((d-1,d-1),hermitian=True) for _ in c]
    A=[cc@y@cc.conj().T for cc,y in zip(C,X)];s=[cp.real(cp.trace(B)) for B in X];W=[t*z*np.eye(d)-B for z,B in zip(s,A)]
    con=[B>>0 for B in X]+[sum(a*b for a,b in zip(c,s))==1]
    gap=cp.Variable()
    for i,j in itertools.combinations(range(n),2):
        Z=cp.Variable((d,d),hermitian=True);con +=[Z>>0,Z-W[i]+W[j]>>0,cp.real(cp.trace(Z+W[j]))<=gap]
    R=np.einsum('ij,i,j,ikl->jkl',x,c,c,P)
    rho=sum(cp.real(cp.trace(B@M)) for B,M in zip(A,R))
    best=None
    for k in range(steps):
        obj=cp.Minimize(gap) if best is None else cp.Maximize(rho)
        cons=con if best is None else con+[gap<=-7e-6]
        prob=cp.Problem(obj,cons)
        try:prob.solve(solver='CLARABEL',max_threads=1)
        except cp.error.SolverError:break
        if X[0].value is None:break
        B=np.array([z.value for z in W]);cost=np.array([z.value for z in A]);score=(G.reshape(-1,d*d)@B.reshape(n,-1).conj().T).real.reshape(len(G),d,n)
        ids=score.argmax(2);sc=score.max(2).sum(1)
        hp=sc.max() if scheme=='free' else mass@sc;hb=max(np.trace(B[j]).real+np.linalg.eigvalsh(B[i]-B[j]).clip(0).sum() for i,j in itertools.combinations(range(n),2))
        if max(hp,hb)<-1e-6 and (best is None or rho.value>best[0]):
            best=(float(rho.value),cost,float(hp),float(hb))
        if k==0 and gap.value>1e-7:break
        if best is not None and k and hp<=gap.value+1e-7 and obj.NAME=='maximize':break
        if best is None and gap.value>=-1e-6:break
        if scheme=='free':
            for idx in np.argsort(sc)[-min(10,len(sc)):]:
                con.append(sum(cp.real(cp.trace(W[j]@G[idx,l])) for l,j in enumerate(ids[idx]))<=gap)
        else:
            H=np.zeros((n,d,d),complex);np.add.at(H,ids.ravel(),(mass[:,None,None,None]*G).reshape(-1,d,d))
            con.append(sum(cp.real(cp.trace(W[j]@H[j])) for j in range(n))<=gap)
    return best
def main(args):
    for key in args:
        f=readframe(key);d=f.shape[1];vis=.75 if d==3 else .65
        for rule in ('free','volume'):
            ans=run(key,vis,rule);print(key,rule,None if ans is None else (ans[0],ans[2:]),flush=True)
            if ans is not None:
                fn=p/(key+'-'+rule+'.npz');np.savez(fn,f=f,A=ans[1],v=vis)
if __name__=='__main__':main(sys.argv[1:])
