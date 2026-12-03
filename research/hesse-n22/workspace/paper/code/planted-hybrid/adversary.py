"""Search a genuine union support ceiling on complex Parseval frames."""
from search import *
def ceiling(f):
    n,d=f.shape;r=f/np.linalg.norm(f,axis=1)[:,None];G=r.conj()@r.T
    ix=np.array(list(itertools.combinations(range(n),d)));T=f[ix].transpose(0,2,1)
    U,e,V=np.linalg.svd(T);bases=U@V
    # Include tiny positive-volume subsets. Degenerate ones are harmless for an upper screen.
    polar=np.max(np.max(abs(r.conj()@bases)**2,axis=1).sum(1))
    pair=1+np.sqrt(np.maximum(0,1-abs(G)**2)).max();pl=0
    tri=np.array(list(itertools.combinations_with_replacement(range(n),3))) if d==4 else None
    for i in range(n):
        Z=G-G[:,i,None]*G[None,i,:];t=Z.diagonal().real;S=t[:,None]+t[None,:]
        b=(S+np.sqrt(np.maximum(0,S*S-4*abs(Z)**2)))/2
        if d==3:pl=max(pl,1+b.max())
        else:
            a,j,k=tri.T;pl=max(pl,1+np.minimum.reduce([t[a]+b[j,k],t[j]+b[a,k],t[k]+b[a,j]]).max())
    return (max(pl,pair,polar)-1)/(d-1)
def run(d,n):
    rng=np.random.default_rng(4991+n+100*d)
    candidates=[frame('random',d,n,j) for j in (0,1,2)]
    if d==3 and n==9:candidates.append(frame('hesse',3,0,0))
    score,f=min(((ceiling(f),f) for f in candidates),key=lambda r:r[0])
    path=[]
    for k in range(35):
        Z=f+(.12,.045,.015,.005)[k%4]*(rng.normal(size=f.shape)+1j*rng.normal(size=f.shape))/np.sqrt(n)
        ev,V=np.linalg.eigh(Z.conj().T@Z);Z=Z@(V*ev**-.5)@V.conj().T
        val=ceiling(Z);path.append(val)
        if val<score or (d==3 and n==9 and k==0):score,f=val,Z
    key=f'walk-{d}-{n}';np.save(root/(key+'.npy'),f)
    print(key,score,flush=True)
if __name__=='__main__':
 for d in [3,4]:
    for n in range(d+1,d*d+1):run(d,n)
