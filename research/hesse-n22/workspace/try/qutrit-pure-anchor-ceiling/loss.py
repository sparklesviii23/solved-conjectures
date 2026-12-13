"""Floating search directly on local feasible costs. No rigorous decision uses this script."""
from sweep import *
from compare import case
import pair
from functools import lru_cache
import clarabel as cl, scipy.sparse as sp
@lru_cache(None)
def scoremeta(sign):
    i,j,c,q=meta(sign,0)
    k=i%(f.N+1)==0
    return i[k]//(f.N+1),j[k],c[k],q
def Hmatrix(sign,x,region):
    i,j,c,q=scoremeta(sign)
    p=np.array([f.trig(s,l)for l,s in enumerate(x)]).ravel()
    y=(p[None,:]**q).prod(axis=1)
    h=np.bincount(i,c*y[j],minlength=190)
    a,b=p[4:6];u,v=p[6:8]
    h[f.pairs.index((2,6))]-=float(factor(region))*(sign*a*u+a*a*(u*u-v*v))
    return f.matrix(h*np.where(f.hm()[0],1.,.5))+np.eye(19)/f.margin
def opt(V,sign,x,region,margin=0.,full=False,seed=None):
    row=case(sign,x)
    H=Hmatrix(sign,x,region)
    M,b,C=pair.program(row,V)
    b[1:10]-=np.r_[1,2,0,0,0,2,0,0,0]*margin
    b[10:]-=np.tile(pair.psd(pair.I),9)*margin
    d,U=np.linalg.eigh(H);B=(U*np.maximum(d,1.e-6))@U.T;N=H-B
    cfg=pair.settings()
    cfg.tol_gap_abs=cfg.tol_gap_rel=cfg.tol_feas=2.e-10
    q=cl.DefaultSolver(sp.csc_matrix(B),np.zeros(19),M,b,C,cfg)
    y0=np.zeros(19)
    y0[:9]=np.array([1.,1.33,.63,.205,-.365,1.33,.63,-.205,-.365])/4.92
    if sign>0:y0[3:5]=0.;y0[7:9]=0.
    if seed is not None:y0=seed.copy()
    last=1.e10
    for i in range(36):
        q.update(q=N@y0)
        t=q.solve()
        if 'Solved' not in str(t.status)and t.r_prim>1.e-7:return 1.
        y0=np.array(t.x)
        val=y0@H@y0
        if abs(last-val)<1.e-11:break
        last=val
    if full:return val/(y0@y0),y0,row,H,t.r_prim,t.status
    return val/(y0@y0)
centers=[
(-1,[.4374999,.4476,.3947,.78971],'outer'),
(-1,[.44525,.44531,.38392,.78443],'low'),
(-1,[.4453,.450795,.36736,.78075],'mixed'),
(-1,[.45542,.455294,.314299,.77116],'high'),
(1,[.437501,.437501,.000001,.00001],'low'),
(1,[.445313,.445313,.000001,.00001],'high')]
def search(job):
    idx,V,it,margin=job
    sign,x,region=centers[idx]
    l=7/16;r=57/128;e=1.e-8
    p,q={'outer':[(0,l-e),(0,.5)],'mixed':[(l,r-e),(r,.5)],'low':[(l,r-e)]*2,'high':[(r,.5)]*2}[region]
    def target(y):return opt(V,sign,y,region,margin)
    res=minimize(target,x,method='Nelder-Mead',bounds=[p,q,(0,1),(0,1)],options={'maxiter':it,'xatol':1.e-6,'fatol':5.e-10})
    return V,idx,res.fun,res.x
def run():
    t=time.perf_counter()
    for i,(sg,x,r)in enumerate(centers):
        a,b,y,H,err,st=opt(V0,sg,x,r,full=True)
        M=data(V0,sg,x,r)[0]
        assert np.max(abs(H-f.matrix(M[:,0]*np.where(f.hm()[0],1.,.5))-np.eye(19)/f.margin))<1.e-9
        print(i,st,a,err,flush=True)
    jobs=[(i,u,100,1.e-7)for u in [.79313,.7933,.7935,.794,.7947]for i in range(6)]
    results=[]
    with ProcessPoolExecutor(int(sys.argv[1]))as ex:
        for v,i,z,x in ex.map(search,jobs):
            print(v,i,round(z,10),x,round(time.perf_counter()-t,1),flush=True)
            if z<0:results.append((v,z,i,x))
    if results:
        v,z,i,x=min(results,key=lambda x:x[:2])
        sg,y,r=centers[i]
        a,b,y,H,err,st=opt(v,sg,x,r,1.e-7,True)
        print('adverse row',v,sg,r,x,a,b,y,err,st)
        np.savez('witness.npz',V=v,point=x,sign=sg,region=r,price=b,row=y,H=H)
if __name__=="__main__":run()
