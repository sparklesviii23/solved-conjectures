"""Find twirlable tilted bases on the two-tetrahedron frame."""
from frames import *
from scipy.optimize import minimize_scalar
def run():
    f=readframe('sicsic');r=f*np.sqrt(2);P=r[:,:,None]*r[:,None,:].conj()
    D=np.array([np.diag([1,1,0,0])]*4+[np.diag([0,0,1,1])]*4)
    A=D-P;B=np.eye(4)-D
    L=[]; rng=np.random.default_rng(8291)
    x=r[0];C=np.linalg.svd(x.conj()[None,:])[2][1:].conj().T
    for it in range(10):
        a=.617 if not L else minimize_scalar(lambda a: -min(a*t+(1-a)*b/2 for t,b,*_ in L),bounds=(0,1),method='bounded').x
        W=-(a*A+(1-a)*B/2)
        for h in (1,2,3):
            N=360;theta=rng.uniform(0,np.pi,N)
            V=np.linalg.qr(rng.normal(size=(N,3,3))+1j*rng.normal(size=(N,3,3)))[0]
            e=np.r_[0,np.ones(h)/np.sqrt(h),np.zeros(3-h)];z=np.eye(4)[0]
            S=np.outer(z,z)+np.outer(e,e);K=np.outer(z,e)-np.outer(e,z)
            for step in range(190):
                O=np.eye(4)+(np.cos(theta)-1)[:,None,None]*S+np.sin(theta)[:,None,None]*K
                U=x[None,:,None]*O[:,0:1,:]+C@V@O[:,1:,:]
                sc=np.einsum('bik,aij,bjk->bka',U.conj(),W,U,optimize=True).real
                labs=sc.argmax(2);G=np.einsum('bkjl,blk->bjk',W[labs],U,optimize=True)
                L0=V.conj().transpose(0,2,1)@C.conj().T@G@O[:,1:,:].transpose(0,2,1)
                s,_,t=np.linalg.svd(np.eye(3)+1.1*(L0-L0.conj().transpose(0,2,1)))
                V=V@s@t
                theta+=1.1*np.einsum('bik,bik->b',G.conj(),U@K).real
            for k in np.argsort(sc.max(2).sum(1))[-8:]:
                scores=[np.einsum('ik,kij,jk->',U[k].conj(),Z[labs[k]],U[k]).real for Z in (A,B)]
                L.append((*scores,h,U[k],labs[k]))
        print(it,a,1-min(a*t+(1-a)*b/2 for t,b,*_ in L),flush=True)
        # A convex combination with equal normalized perpendicular and other costs.
        res=linprog([t for t,b,*_ in L],A_eq=[[1]*len(L),[t-b/2 for t,b,*_ in L]],b_eq=[1,0])
        print('mixture',res.success,1-res.fun if res.success else None,flush=True)
        if res.success and (1-res.fun>.77365869 or it==9):
            data=[[h,packc(U),lab.tolist(),round(w*SCALE)] for (t,b,h,U,lab),w in zip(L,res.x) if w>0]
            (p/'two_planes.json').write_text(json.dumps(data));return
if __name__=='__main__':run()
