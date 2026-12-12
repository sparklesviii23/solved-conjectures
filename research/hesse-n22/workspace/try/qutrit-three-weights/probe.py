"""Simultaneous weight variables on all three contacts."""
from nested import *
from localcone import make as make2
def wh(D,deg,include):
    m=9*(D+1)+2*(D+2)+include*(D+2)
    return m,len(pows(deg))*m+3*(1+int(include))+(2+2*include)*max(0,deg-2)
def pows(deg):
    return [(0,0),(1,0),(0,1),(1,1)]+[(k,l) for k in range(deg+1) for l in range(deg+1-k) if k+l>=2 and (k,l)!=(1,1)]
def findmat(r,b,P,D,deg,include):
    # P = array of weight triples, units 9p. Final coordinate is global weighted trace.
    n=len(P)
    m,L=wh(D,deg,include)
    a=9*(D+1)
    T=np.eye(13)[0:12:4];O=np.eye(13)[12]
    V=features(r,b,D,0)
    W=np.zeros((n,L+1,13))
    for i,j,k in perms:
        u,v,w=P[:,i,None,None],P[:,j,None,None],P[:,k,None,None]
        r0=2*abs(r[i].conj()@r[j])**2-1
        g=V[occ(i,j)]
        f=direct(r,b,i,j,0,0,D)
        f1=direct(r,b,i,j,1/9,0,D)-f
        f2=direct(r,b,i,j,0,1/9,D)-f
        B=np.zeros((n,m,13))
        B[:,:len(g),:12]=w*g-9/7*(f+u*f1+v*f2)
        if include:B[:,len(g):,:]=(w*T[k]-(9*O-u*T[i]-v*T[j])/7)*(r0**np.arange(D+2))[:,None]
        # count weights and known first moments
        y=np.r_[g[a+1],0]
        x=(1+r0)/2
        C=[(v-(9-u)/8)*T[i],(v*x-(3-u)/8)*T[i],v*y-3/8*T[i]]
        if include:C+=[v*T[j]-(9*O-u*T[i])/8,(v-(9-u)/8)*O,(v*x-(3-u)/8)*O]
        z=0
        for a1,a2 in pows(deg):
            W[:,z:z+m]+=u**a1*v**a2*B;z+=m
        # row moments and label count: include u and constant versions
        for g0 in C:
            W[:,z:z+1]+=u*g0;z+=1
        for h in range(2,deg):
            for g0 in C[:2]+(C[3:5] if include else []):
                W[:,z:z+1]+=u**h*g0;z+=1
        assert z==L
        W[:,-1]+=u[:,0]*T[i]/6
    return W
def verify():
    from localcone import sigma
    rng=np.random.default_rng(42);n=9
    for _ in range(3):
        q=np.linalg.qr(rng.normal(size=(n,3))+1j*rng.normal(size=(n,3)))[0]
        p=(abs(q)**2).sum(1)/3
        r=q/np.sqrt(3*p[:,None])
        v=np.linalg.svd(r[:,None,:].conj(),full_matrices=True)[2][:,1:,:].conj().transpose(0,2,1)
        b=v[:,None]@sigma@v.conj().transpose(0,2,1)[:,None]/2
        y=rng.normal(size=(n,4));y[:,0]=np.exp(y[:,0]);y/=p@y[:,0]
        U=0
        for f0 in itertools.combinations(range(9),3):
            f=list(f0)
            U+=findmat(r[f],b[f],9*p[None,f],2,2,True)[0]@np.r_[y[f].ravel(),1.]
        print(np.max(abs(U[:-1])),U[-1],len(U),flush=True)
        assert np.max(abs(U[:-1]))<1e-10
def gen(N,lo,v,D,deg,inc,steps):
    rng=np.random.default_rng(5)
    rays=list(grid(rng,int(os.getenv('RAND',0))))
    if N<len(rays):sel=np.unique(np.r_[rng.choice(len(rays),N,replace=False),0:35,386:418])
    else:sel=range(len(rays))
    PP=np.array(list(itertools.product(list(map(float,os.getenv('PP','0,.5,1,1.5,2,3').split(','))),repeat=3)))
    alpha=(1-v)/3
    t0=clock()
    pool=[];skips=0
    for ix in sel:
        r=rays[ix]
        so,b=make2(r,alpha=alpha,lo=lo,hi=lo*(1/alpha-2))
        t=so.solve()
        if 'Solved' not in str(t.status):skips+=1;continue
        fam=PP
        if not os.getenv('BOX'):
            mask=np.linalg.eigvalsh(np.einsum('ni,ia,ib->nab',PP,r,r.conj()))[:,-1]<3.0000001
            fam=PP[mask]
        W=findmat(r,b,fam,D,deg,inc)
        pool.append((so,W,ix,fam,[np.r_[t.x[:12],1.]]))
    d=pool[0][1].shape[1]
    lp=hi.Highs()
    for k,t in dict(output_flag=False,threads=1,primal_feasibility_tolerance=1e-8,dual_feasibility_tolerance=1e-8).items():lp.setOptionValue(k,t)
    lp.addCols(d,np.r_[np.zeros(d-1),-1.],np.full(d,-1.),np.full(d,1.),0,[],[],[])
    # compact init
    for so,R,ix,names,data in pool:
        for t in data:add(lp,R[rng.choice(len(R),min(int(os.getenv('INITIAL',10)),len(R)),replace=False)]@t)
    print('pool',len(pool),sum(len(w) for _,w,*_ in pool),'skipped',skips,'dimension',d,'init',clock()-t0,flush=True)
    for it in range(steps):
        lp.run()
        assert lp.getModelStatus()==hi.HighsModelStatus.kOptimal,lp.getModelStatus()
        z=np.array(lp.getSolution().col_value)
        print(it,'margin %.8g rows %d time %.2f'%(z[-1],lp.getNumRow(),clock()-t0),end=' ',flush=True)
        if os.getenv('SAVE'):np.savez(os.getenv('SAVE'),z=z,lo=lo,D=D,deg=deg,v=v)
        if z[-1]<1e-7:print('blocked',flush=True);break
        worst=0.;cuts=[];ns=0
        for r0,(so,R,ix,names,data) in enumerate(pool):
            T=np.einsum('a,bac->bc',z,R)
            vals=np.stack(data)@T.T
            score=vals.max(0)
            order=np.argsort(-score)
            if np.max(score)>1e-7:
                for ind in order[:2]:
                    if score[ind]>1e-7:cuts.append(R[ind]@data[vals[:,ind].argmax()])
            order=order[:int(os.getenv('LIMIT',1))]
            if os.getenv('CYCLE'):
                extra=[(it*q0+t0_+r0)%len(T) for q0 in [int(os.getenv('CYCLE'))] for t0_ in range(q0)]
                order=np.unique(np.r_[order,extra])
            for u in order:
                t=T[u];scale=max(1e-6,max(abs(t)))
                so.update(q=np.r_[-t[:12]/scale,np.zeros(10)])
                w=so.solve()
                if 'Solved' not in str(w.status):continue
                ns+=1;value=-scale*w.obj_val+t[-1]
                worst=max(worst,value)
                if value>1.e-7:
                    h0=np.r_[w.x[:12],1.]
                    data.append(h0)
                    vals=T@h0
                    sel=np.flatnonzero(vals>1.e-7)
                    if len(sel)>3:sel=np.argsort(-vals)[:3]
                    cuts.extend(R[sel]@h0)
        print('max trip',worst,len(cuts),'solves',ns,'time',round(clock()-t0,2),flush=True)
        if not len(cuts):break
        add(lp,np.stack(cuts))
if __name__=='__main__':
    if len(sys.argv)<2:verify()
    else:gen(int(sys.argv[1]),*map(float,sys.argv[2:4]),*map(int,sys.argv[4:]))
