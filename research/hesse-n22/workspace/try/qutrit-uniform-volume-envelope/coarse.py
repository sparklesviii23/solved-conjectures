from stress import *
def robust(tag,src,out,margin=.001,loops=16):
    data=np.load(tag+'.npz');args=data['args']
    t=time.perf_counter()
    d=np.load(src+'.npz');G=d['G'];val=d['val']
    x=np.linspace(0,1,1001)
    J=np.zeros_like(G[:,:3]);G=np.vstack([G,np.column_stack([x,x,np.ones_like(x),np.zeros_like(x)])])
    J=np.vstack([J,np.tile([0,0,1],(len(x),1))])
    V=np.r_[val,np.zeros(len(x))]
    L=np.vstack([features(G[kk],J[kk],*args)[0] for kk in np.array_split(np.arange(len(G)),30)])
    free=2*args[0]+3
    c=np.zeros(L.shape[1]);c[free]=1;c[free+3]=1
    B,y=equalities(args)
    rho=((G[:,:3]-.25)**2*(1-J)).sum(axis=1)
    rho+=G[:,3]*(G[:,3]-.375)**2
    rhs=V-margin*rho
    old=data['coef']
    bad=L@old-rhs
    ix=np.unique(np.r_[np.argsort(bad)[-400:],np.arange(0,len(L),60)])
    best=-1
    for k in range(loops):
        sol=linprog(-c,A_ub=L[ix],b_ub=rhs[ix],A_eq=B,b_eq=y,bounds=[(-100.,100.)]*free+[(0.,100.)]*(len(c)-free),method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-10})
        if not sol.success:
            print("miss",k,sol.message,flush=True)
            return
        bad=L@sol.x-rhs;ids=np.argsort(bad)
        print(k,'active',len(ix),'gain',-sol.fun,'miss',sum(bad>1.e-7),'max',max(bad),'worst',G[ids[-1]],'time',time.perf_counter()-t,flush=True)
        if max(bad)<1.e-7 or k==loops-1:
            np.savez(out+'.npz',coef=sol.x,args=args,free=free,margin=margin,ix=ix,dual=-sol.ineqlin.marginals)
            return
        ix=np.unique(np.r_[ix,ids[-min(150,sum(bad>1.e-8)):]])
if __name__=="__main__":robust(*sys.argv[1:4],float(sys.argv[4]))
