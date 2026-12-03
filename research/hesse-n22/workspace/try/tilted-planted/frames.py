"""Produce primal labeled mixtures by column generation on pivot-row profiles."""
import os
for key in ('VECLIB_MAXIMUM_THREADS','OPENBLAS_NUM_THREADS','OMP_NUM_THREADS'):os.environ[key]='1'
import numpy as np, sys, json, gzip
from pathlib import Path
from scipy.optimize import linprog
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'planted-hybrid'))
from search import pack,packc,unpack,readframe,SCALE

def solve(name):
    old=json.loads(gzip.decompress((p.parent/'planted-hybrid'/(name+'.gz')).read_bytes()))
    f=readframe(name);n,d=f.shape;rays=f/np.linalg.norm(f,axis=1)[:,None]
    E=f[:,:,None]*f[:,None,:].conj();white=np.eye(d)*np.sum(abs(f)**2,axis=1)[:,None,None]/d
    vec=lambda a:pack(a)[:-1].ravel()
    cols=[np.r_[-vec(E-white),0]];records=[None]
    def add(U,labels,tag):
        M=np.zeros_like(E);V=U.T;np.add.at(M,labels,V[:,:,None]*V[:,None,:].conj())
        cols.append(np.r_[vec(M),1]);records.append([tag,list(map(int,labels)),packc(U)])
    for tag,labels,(real,imag),wt in old['union']['mix']:
        add((np.array(real)+1j*np.array(imag))/SCALE,labels,tag)
    for j in range(n):add(np.eye(d),[j]*d,['b'])
    # Artificial coordinates give a feasible initial LP despite rounded input.
    m=len(cols[0]);start=len(cols)
    cols.extend(np.eye(m));cols.extend(-np.eye(m));records.extend([None]*(2*m))
    rng=np.random.default_rng(9208)
    for it in range(60):
        c=np.zeros(len(cols));c[0]=-1;c[start:start+2*m]=10
        lp=linprog(c,A_eq=np.array(cols).T,b_eq=np.r_[vec(white),1],bounds=(0,None),method='highs')
        assert lp.success
        if lp.x[0]>(.79314 if d==3 else .78235) and max(lp.x[start:start+2*m])<1e-9:
            old['union']=dict(v=int(lp.x[0]*SCALE),mix=[[*rec,int(w*SCALE)] for rec,w in zip(records,lp.x) if rec and w>1e-12])
            data={k:old[k] for k in ('name','scale','frame','union')}
            (p/(name+'.gz')).write_bytes(gzip.compress(json.dumps(data,separators=(',',':')).encode(),mtime=0))
            print(name,it,lp.x[0],flush=True);return
        y=lp.eqlin.marginals;W=unpack(np.vstack([y[:-1].reshape(n-1,d*d),np.zeros(d*d)]),d)
        W/=max(np.linalg.norm(W,axis=(1,2)));W+=2*np.eye(d)
        for i,x in enumerate(rays):
            C=np.linalg.svd(x.conj()[None,:])[2][1:].conj().T
            for h in sorted({1,d-1}):
                # Right pivot row (cos theta,sin theta/sqrt(h) repeated h,0...).
                # Column phases are free; use fixed real row and optimize the left complement.
                theta=rng.uniform(0,np.pi/2,36)
                V=np.linalg.qr(rng.normal(size=(36,d-1,d-1))+1j*rng.normal(size=(36,d-1,d-1)))[0]
                e=np.r_[0,np.ones(h)/np.sqrt(h),np.zeros(d-1-h)];z=np.eye(d)[0]
                P=np.outer(z,z)+np.outer(e,e);K=np.outer(z,e)-np.outer(e,z)
                def shape(t):
                    return np.eye(d)+(np.cos(t)-1)[:,None,None]*P+np.sin(t)[:,None,None]*K
                for step in range(35):
                    O=shape(theta);U=x[None,:,None]*O[:,0:1,:]+C@V@O[:,1:,:]
                    scores=np.einsum('bik,aij,bjk->bka',U.conj(),W,U,optimize=True).real
                    labs=scores.argmax(2)
                    D=np.einsum('bkjl,blk->bjk',W[labs],U,optimize=True)
                    # Tangent ascent on U(d-1) and the tilt angle.
                    L=C.conj().T@D@O[:,1:,:].transpose(0,2,1)
                    L=V.conj().transpose(0,2,1)@L
                    grad=L-L.conj().transpose(0,2,1)
                    S,_,T=np.linalg.svd(np.eye(d-1)+1.3*grad)
                    V=V@S@T
                    theta+=1.3*np.einsum('bik,bik->b',D.conj(),U@K).real
                totals=scores.max(2).sum(1)
                for b in np.argsort(totals)[-8:]:
                    add(U[b],labs[b],['t',i,h])
    print(name,'unresolved',lp.x[0],flush=True)
if __name__=='__main__':
    for name in sys.argv[1:]:solve(name)
