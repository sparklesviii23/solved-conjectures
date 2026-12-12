from joint import *
from testgrid import Run,heavy
import heavy as h
def opdata(D,r,s0,m):
    R=[(m,m*10),(s0,s0)]
    P=Gram.__new__(Gram)
    P.limits=R;P.K=2;P.dt=37
    P.d=d=121
    P.cols=[];P.sizes=[];P.cones=[]
    E=[];G=[];traces=[];P.sc=[];full=[]
    for c in [(0,0,0),(0,0,1)]:
        M,t,s,keys,jj,sc,tr,ind=data(c,D,R)
        V=sparse.lil_matrix((len(ind),d+1))
        for i,k in enumerate(ind):
            V[i,k]=1
            if c[-1] and 27<=k<37:V[i,111+(k-27)]=1
        C=(M[:,:len(ind)]@V.tocsr()).tocsr()
        B=(M[:,len(ind):]@sparse.diags(sc)).tocsr()
        E.append(C[jj]);G.append(B[jj])
        traces.append(tr);P.sc.append(sc)
        P.cones.extend(cones(s))
        full.append((C,B));P.sizes.append(len(sc));P.cols.append((c,keys,s))
    P.sc=np.concatenate(P.sc)
    P.trace=np.concatenate(traces)
    P.A=sparse.hstack([sparse.vstack(E),sparse.block_diag(G)]).tocsc()
    P.full=full
    P.n=P.A.shape[1];ng=len(P.sc)
    P.B=sparse.hstack([sparse.csr_matrix((ng,d+1)),-sparse.eye(ng)]).tocsc()
    P.cuts=[]
    return P
def runheavy(r,s0,m,N,D,loops):
    g=heavy(r,s0,m,N)
    e=Run(g,r,s0)
    P=opdata(D,r,s0,m)
    # Get a valid initial dual by evaluating a diagnostic coefficient vector
    z=np.load('p.npz')['Z'][:P.d]
    best=-1e30;t0=now()
    for _ in range(loops):
        u,c,mx,k=e.cost(z)
        P.cuts.append(c)
        t,w,x=P.solve()
        if w<1e-7:print('blocked',flush=True);break
        u,c,mx,k=e.cost(t)
        val=u[-1]-3*mx
        print('it',_,'lp %.8g cut %.8g gap %.3g iter %d total %.3g'%(u[-1],t@c,mx,k,now()-t0),flush=True)
        if val>best:
            best=val
            np.savez(os.getenv('SAVE','hgram'),t=t,u=w,x=x,cuts=P.cuts,r=r,s0=s0,m=m,D=D,margin=val)
        if w-val<1e-6 or val>1e-4:break
        z=t
if __name__=='__main__':runheavy(*map(float,sys.argv[1:4]),*map(int,sys.argv[4:]))
