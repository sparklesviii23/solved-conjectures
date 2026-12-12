from polish import *
def polish2(src,out,loops=500):
    f=dict(np.load(src));R=float(f['R']);D=int(f['D'])
    M,t,s,keys,r,sc,tr,ind=data((0,0,0),D,[(1,R)],extra=0)
    weight=float(os.getenv('WG',0.5))
    scale=np.r_[np.full(35,weight),sc]
    B=(M@sparse.diags(scale)).tocsr()
    A=B[r]
    L=la.cho_factor((A@A.T).toarray())
    x0=np.r_[f['t'],f['x']]/scale
    P=Project(M,sc,s)
    def proj(x):return x-(A.T@la.cho_solve(L,A@x))
    def clip(x):return np.r_[x[:35],P.clip(x[35:])]
    x=x0.copy()
    best=1.e30
    for i in range(loops+1):
        # Douglas-Rachford consensus
        z=clip(x)
        res=np.linalg.norm(B@z,1)
        if i in (0,1,2,4,8,16,32,64,100,200,500,loops):print(i,res,np.linalg.norm(z-x0),np.linalg.norm((z-x0)[:35])*weight,flush=True)
        if res<best:best=res;sol=z*scale
        if res<1e-8:break
        x+=proj(2*z-x)-z
    print('best',best,flush=True)
    t=sol[:35]
    from uniform import Oracle
    e=Oracle(R,int(f['N']),int(f['K']))
    z,c,mx,k=e.cost(t)
    print('updated margin',z[-1],'gap',mx,flush=True)
    f.update(t=t,x=sol[35:],z=z,margin=z[-1])
    np.savez(out,**f)
if __name__=='__main__':polish2(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
