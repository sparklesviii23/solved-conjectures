from census import *
def robust(r,F=None,v=.79313):
    q=build(r[None])[1][0]
    M,b,C=program(q,0,v)
    h=np.tile(psd(I),9)
    h[21*6:]/=3.
    y=np.r_[np.zeros(13),h]
    Z=np.column_stack([M.toarray(),y])
    if F is not None:
        Z=np.vstack([Z,np.column_stack([-np.pad(F,((0,0),(0,10))),np.ones(len(F))])])
        b=np.r_[b,np.zeros(len(F))];C.append(cl.NonnegativeConeT(len(F)))
    st=settings()
    st.max_iter=200;st.tol_gap_abs=st.tol_gap_rel=st.tol_feas=1.e-8
    sol=cl.DefaultSolver(sp.csc_matrix((23,23)),np.r_[np.zeros(22),-1.],sp.csc_matrix(Z),b,C,st)
    t=sol.solve()
    return t.x[-1],t.status,np.array(t.x[:12]),np.array(t.z),max(t.r_prim,t.r_dual)
def audit():
    d=np.load("census.npz");R=d["rows"];W=d["results"]
    out=[]
    for i,rows in enumerate(R):
        vals=[];stats=[]
        for r in rows:
            v,t,c,z,res=robust(r)
            vals.append(v);stats.append(str(t))
        j=np.argmin(vals)
        print(d["labels"][i],"min local",vals[j],"unknown",sum("Solved"not in s for s in stats),"negative",sum(a<-1.e-7 for a in vals),"joint",sum(a<-1.e-7 and not np.isfinite(w)for a,w in zip(vals,W[i,:,1])),flush=True)
        out.append(vals)
    M=np.array(out)
    print("summary",M.min(axis=1).max(),np.sum(M.min(axis=1)<-1.e-7),np.sum(M<-1.e-7))
    np.savez("local.npz",scores=M)
if __name__=="__main__":audit()
