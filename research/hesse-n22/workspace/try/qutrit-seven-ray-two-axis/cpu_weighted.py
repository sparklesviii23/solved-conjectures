"""Conic minimization of weighted rotation or weighted quadratic lower bound on R <= 0."""
from cpu_conic import *

def weighted(c,quadratic):
    r=unpack(c['r']); w=np.array(c['weights']);F,B,U=features(r)
    volume=np.prod(w[T],axis=1)*abs(np.linalg.det(r[T]))**2;volume/=volume.sum()
    # Very small weights remain part of replay; pruning is only for the conic search.
    good=np.flatnonzero(volume>1e-12);K=len(good);f=F.reshape(35,12,4,28)[good].reshape(-1,4,28)
    n=28+K
    d=np.zeros((K,4,3,28));ii=np.arange(K)
    for k in range(3):
        for h in range(3):
            if k!=h:d[ii,:,k,4*T[good,h]]=2
    d=d.reshape(K*12,28)
    def extend(x):
        return np.pad(x,((0,0),(0,K)))
    add=np.repeat(np.eye(K),12,axis=0)
    lines=[];cones=[];rd=np.zeros((1,n));rd[0,:28:4]=2
    lines=[rd,np.pad(-np.eye(28),((0,0),(0,K)))];cones=[clarabel.ZeroConeT(1)]+[clarabel.SecondOrderConeT(4)]*7
    if quadratic:
        for sign in (-1,1):
            # z - f0 - sign*f3 >= (f1²+f2²)/den (Lorentz representation)
            linear=extend(-f[:,0]-sign*f[:,3]);linear[:,28:]=add
            L=np.stack([linear+extend(d),2*extend(f[:,1]),2*extend(f[:,2]),linear-extend(d)],axis=1)
            lines.append(-L.reshape(-1,n));cones.extend([clarabel.SecondOrderConeT(4)]*len(f))
    else:
        L=extend(-f[:,0]);L[:,28:]=add
        lines.append(-np.stack([L,extend(f[:,1]),extend(f[:,2]),extend(f[:,3])],axis=1).reshape(-1,n))
        cones.extend([clarabel.SecondOrderConeT(4)]*len(f))
    A=np.vstack(lines);q=np.r_[np.zeros(28),volume[good]]
    settings=clarabel.DefaultSettings();settings.verbose=False
    settings.tol_gap_abs=settings.tol_gap_rel=settings.tol_feas=2e-9
    cuts=[]
    for it in range(100):
        ac=sparse.csc_matrix(np.vstack([A,*cuts]));b=np.zeros(ac.shape[0]);b[0]=1
        tail=[clarabel.NonnegativeConeT(len(cuts))] if cuts else []
        sol=clarabel.DefaultSolver(sparse.csc_matrix((n,n)),q,ac,b,cones+tail,settings).solve()
        assert str(sol.status) in ('Solved','AlmostSolved'),sol.status
        y=np.array(sol.x[:28]).reshape(7,4);rep=payoffs(y,B,U);rz,vec=rep[1:]
        if rz.max()<1e-8: break
        for index in np.where(rz>3e-9)[0]:
            i,j=IJ[index];v=vec[index];extra=np.zeros((7,4));extra[i,0]=-5/3;extra[j,0]=1/6
            extra[i]+=np.einsum('d,pde,e->p',v.conj(),B[i],v).real
            extra[j]-=np.einsum('d,pde,e->p',v.conj(),B[j],v).real
            cuts.append(np.r_[extra.ravel(),np.zeros(K)])
    else: raise RuntimeError('unresolved repeat cut')
    y[:,0]=np.maximum(y[:,0],np.linalg.norm(y[:,1:],axis=-1));y/=2*y[:,0].sum()
    uniform=np.zeros((7,4));uniform[:,0]=1/14
    _,ru,_=payoffs(uniform,B,U);_,rz,_=payoffs(y,B,U)
    mask=rz>-1e-9
    if mask.any():
        a=np.max((rz[mask]+1e-9)/(rz[mask]-ru[mask]));y=(1-a)*y+a*uniform
    gv,rz,_=payoffs(y,B,U);g=(F@y.ravel()).reshape(35,4,3,4)
    den=np.stack([2*(y[T[:,(k+1)%3],0]+y[T[:,(k+2)%3],0]) for k in range(3)],axis=1)
    quad=g[...,0]+abs(g[...,3])+(g[...,1]**2+g[...,2]**2)/den[:,None,:]
    wg=volume@gv.max(axis=(1,2));wq=volume@quad.max(axis=(1,2))
    assert np.min(gv-quad)>-1e-9 and rz.max()<0
    val=wq if quadratic else wg
    assert abs(val-sol.obj_val)<5e-7
    return dict(name=c['name'],objective='quadratic' if quadratic else 'full',absolute=float(val),weighted_full=float(wg),
                weighted_quadratic=float(wq),full=float(gv.max()),repeat=float(rz.max()),cost=y.tolist(),cuts=len(cuts))
if __name__=='__main__':
    inputs=[]
    for f in ('cpu_multistart.json','cpu_family.json'):
        for d in json.loads((HERE/f).read_text()):
            if 'check' in d:inputs.append(dict(d['geometry'],name=f'{f}:{d["start"]}'))
    if len(sys.argv)>1:
        inputs=json.loads(Path(sys.argv[1]).read_text())
    out=[]
    for c in inputs:
        for quad in (True,False):out.append(weighted(c,quad))
        print(c['name'],out[-2]['absolute'],out[-1]['absolute'],flush=True)
        (HERE/'cpu_weighted.json' if len(sys.argv)<3 else Path(sys.argv[2])).write_text(json.dumps(out))
