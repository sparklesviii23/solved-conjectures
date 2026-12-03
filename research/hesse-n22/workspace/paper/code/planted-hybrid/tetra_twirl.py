"""Refine the two-tetrahedron pure lower certificate using both active moment coordinates."""
from search import *
from symmetry import group
from scipy.optimize import linprog
def run():
    key='sicsic';f=readframe(key);g=f/np.linalg.norm(f,axis=1)[:,None];P=g[:,:,None]*g[:,None,:].conj()
    file=root/(key+'.gz');rec=json.loads(gzip.decompress(file.read_bytes()))
    a,b,*_=rec['auxplant']['coeff'];center=b/a;Q=np.diag([1,1,0,0]);F=np.eye(4)-Q
    QQ=np.array([Q]*4+[F]*4);C=np.eye(4)[:,1:];rng=np.random.default_rng(10384)
    seeds=[];mom=[]
    for delta in (0,-.01,.01,-.0001,.0001,-1e-6,1e-6,-.1,.1):
        Z=C.T@(P+(center+delta)*QQ)@C
        pats=[(1,1,1),(1,1,4),(1,4,4),(1,4,5),(4,4,4),(4,4,5),(4,5,6)]
        for pp in pats:
            X=Z[list(pp)];V=np.linalg.qr(rng.normal(size=(16,3,3))+1j*rng.normal(size=(16,3,3)))[0]
            for _ in range(45):
                for j,k in ((0,1),(0,2),(1,2)):
                    pv=V[:,:,[j,k]];_,rot=np.linalg.eigh(pv.conj().transpose(0,2,1)@(X[j]-X[k])@pv);V[:,:,[j,k]]=pv@rot[:,:,::-1]
            for v in V[:2]:
                U=np.column_stack([g[0],C@v]);ids=[0,*pp]
                mom.append([1,*[np.einsum('ij,jik,kj->',U.conj(),A[ids],U).real for A in (QQ,P)]])
                seeds.append((U,ids))
    X=np.column_stack([np.array(mom).T,[0,-2,-3]]);obj=np.zeros(X.shape[1]);obj[-1]=-1
    sol=linprog(obj,A_eq=X,b_eq=[1,2,1],method='highs');assert sol.success
    v=sol.x[-1];rr=[]
    A=g[:4,:2];base=A[:2].T;us={}
    for perm in set(tuple(p[:4]) for p in group(key) if p[0]<4):
        y=A[list(perm[:2])].T.copy();y[:,1]*=np.vdot(base[:,0],base[:,1])/np.vdot(y[:,0],y[:,1])
        U=y@np.linalg.inv(base);assert np.min(np.abs(np.sum((A@U.T).conj()*A[list(perm)],1)))>.999999
        us[perm]=U
    for s0 in np.flatnonzero(sol.x[:-1]>1e-10):
        U,ids=seeds[s0];count=len(us)**2*4
        for a,ua in us.items():
            for b,ub in us.items():
                for sign,swap in itertools.product((1,-1),range(2)):
                    G=np.zeros((4,4),complex);G[:2,:2]=ua;G[2:,2:]=sign*ub
                    labels=np.array([*a,*[j+4 for j in b]])
                    if swap:G=np.roll(G,2,axis=0);labels=(labels+4)%8
                    rr.append([['p',int(labels[0])],labels[ids].tolist(),packc(G@U),int(sol.x[s0]*SCALE/count)])
    print(v,len(rr),flush=True)
    if int(v*SCALE)>rec['plant']['v']:
        rec['plant'].update(v=int(v*SCALE),mix=rr);file.write_bytes(gzip.compress(json.dumps(rec,separators=(',',':')).encode(),mtime=0))
if __name__=='__main__':run()
