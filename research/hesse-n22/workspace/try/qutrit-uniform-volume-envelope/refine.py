from adverse import *
def refine(tag,src,out,pen=.001,loops=14,kbase=.0001):
    d=np.load(tag+'.npz');args=d['args'];z=d['coef']
    free=int(d['free']);t=time.perf_counter()
    Tpoly=reducepoly(args)
    data=np.load(src+'.npz')
    G=data['G'];val=data['val']
    x=np.linspace(0,1,1001)
    J=np.zeros_like(G[:,:3]);G=np.vstack([G,np.column_stack([x,x,np.ones_like(x),np.zeros_like(x)])])
    J=np.vstack([J,np.tile([0,0,1],(len(x),1))])
    V=np.r_[val,np.zeros(len(x))]
    L=np.vstack([features(G[kk],J[kk],*args)[0] for kk in np.array_split(np.arange(len(G)),30)])
    E=((G[:,:3]-.25)**2*(1-J)).sum(axis=1)
    rho=E+2*G[:,3]*(G[:,3]-.375)**2
    B,y=equalities(args)
    c=np.zeros(L.shape[1])
    c[free]=1;c[free+3]=1
    ix=d['ix'][d['dual']>1.e-7]
    h=np.unique(np.r_[ix,np.argsort(V-L@z-pen*rho)[:150],np.arange(0,len(L),200)])
    L1=L[h];V1=V[h];r1=rho[h];g1=G[h];j1=J[h]
    for k in range(loops):
        obj=np.r_[.00003*np.ones(len(c))*(np.arange(len(c))>=free),-1.]
        bnd=[(-50.,50.)]*free+[(0.,50.)]*(len(c)-free)+[(0.,.1)]
        sol=linprog(obj,A_ub=np.vstack([np.c_[L1,r1],np.r_[-c,0.]]),b_ub=np.r_[V1,-kbase],A_eq=np.c_[B,np.zeros(len(y))],b_eq=y,bounds=bnd,method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
        if not sol.success:
            print("miss",k,sol.message,flush=True)
            return
        z=sol.x[:-1];pad=sol.x[-1]
        viol=L@z+pad*rho-V
        nf=sum(viol>1.e-8)
        FF=polygrad(Tpoly,z)
        A=search(FF,125,81958+k,pad)
        extra={}
        for f,M,b,u in A:
            if f< -1.e-9:extra.setdefault(tuple(M.round(5)),(M,b))
        print(k,'cuts',len(L1),'margin',pad,'gain',c@z,'miss',nf,'max',max(viol),'new',len(extra),'min',A[0][0],'worst',A[0][1].round(5),'time',time.perf_counter()-t,flush=True)
        np.savez(out+'.npz',coef=z,args=args,free=free,pad=pad,dual=-sol.ineqlin.marginals[:-1],G=g1,J=j1,V=V1,rho=r1)
        if max(viol)<1.e-7 and A[0][0]>-1.e-7 and k>=3:return
        H=np.argsort(viol)[::-1][:min(nf,100)]
        g1=np.vstack([g1,G[H]]);j1=np.vstack([j1,J[H]])
        L1=np.vstack([L1,L[H]]);V1=np.r_[V1,V[H]];r1=np.r_[r1,rho[H]]
        if extra:
            Z=np.vstack([r[0] for r in extra.values()])
            w=np.array([r[1] for r in extra.values()])
            g1=np.vstack([g1,Z]);j1=np.vstack([j1,np.zeros((len(Z),3))])
            L1=np.vstack([L1,features(Z,np.zeros((len(Z),3)),*args)[0]])
            V1=np.r_[V1,w];r1=np.r_[r1,((Z[:,:3]-.25)**2).sum(axis=1)+2*Z[:,3]*(Z[:,3]-.375)**2]
if __name__=="__main__":refine(*sys.argv[1:4],float(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6]))
