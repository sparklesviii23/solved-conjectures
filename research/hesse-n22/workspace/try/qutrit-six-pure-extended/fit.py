"""Newton corrections of the equality residual, preserving positivity by congruence."""
from tensor import *
from scipy import sparse
from time import perf_counter as clock
from collections import defaultdict
def groups(A,sizes):
    a=0
    inds=defaultdict(list);row=defaultdict(list)
    for n in sizes:
        l=n*(n+1)//2
        y=np.unique(A.indices[A.indptr[a]:A.indptr[a+l]])
        if not len(y):y=np.array([0],int)
        key0=n,round(5*np.log2(len(y)))
        nb=max(1,int(2.e6/(len(y)*n*n+len(y)**2)))
        key=key0[0],key0[1],int(a//max(nb*l,1)) if n>=8 else 0
        inds[key].append(np.arange(a,a+l));row[key].append(y);a+=l
    assert a==A.shape[1]
    stats=np.zeros(3)
    return [solver.Temporary(k[0],np.stack(ix),row[k],A,stats) for k,ix in inds.items()]
def schur(g,x,H):
    # For derivative delta X = U X + X U. Pair with A_i by the trace.
    X=g.unpack(x)
    a,b=g.ab
    Z=np.zeros(g.shape)
    Z.ravel()[g.addr]=g.values
    Z[:,:,b,a]=Z[:,:,a,b]
    Y=Z@X[:,None]
    Y=Y+solver.tr(Y)
    T=np.ascontiguousarray(Y[:,:,a,b]*g.scale)
    B=np.ascontiguousarray(Z[:,:,a,b]*g.scale)
    solver.schur_add(H,g.rows,T@solver.tr(B))
def trial(g,x,u,lin,sq):
    X=g.unpack(x);Y=g.unpack(u)
    DX=Y@X
    g.put(DX+solver.tr(DX),lin)
    g.put(DX@Y,sq)
def refine(P,z,x,nit=8):
    C,B,sizes,keys,scale,trace,ix=P
    C0=C[:,:-1]
    x=x/scale
    def error(z,x):return B@x+C@z
    start=clock()
    C1=C0[ix];A=B[ix]
    d=1/np.maximum(np.sqrt((C1*C1).sum(1)+np.asarray(A.multiply(A).sum(1))[:,0]),1e-20)
    A=(sparse.diags(d)@A).tocsc()
    C1=C1*d[:,None]
    ops=groups(A,sizes)
    print('system',A.shape,len(ops),z[-1],clock()-start,flush=True)
    for step in range(nit):
        gap=error(z,x)
        print(step,'residual l1 linf',np.abs(gap).sum(),np.abs(gap).max(),'time',clock()-start,flush=True)
        if abs(gap).sum()<2.e-11:break
        H=C1@C1.T
        for g in ops:schur(g,x,H)
        deltas=solver.Chol(H).solve(-gap[ix]*d)
        u=A.T@deltas
        lin=np.zeros_like(x);sq=np.zeros_like(x)
        for g in ops:trial(g,x,u,lin,sq)
        dz=np.r_[C1.T@deltas,0.]
        r1=error(dz,lin);r2=B@sq
        t=1.
        while t>1.e-8 and np.abs(gap+t*(r1+t*r2)).sum()>np.abs(gap).sum()*.9999999:t*=.5
        print('candidate',t,'linear',np.abs(gap+r1).sum(),'quadratic',np.abs(r2).sum(),'dir',np.abs(u).max(),flush=True)
        if t<1.e-8:break
        x=x+t*(lin+t*sq)
        z=z+t*dz
    return z,x*scale

if __name__=='__main__':
    vis=Q(env("VIS",".79313"))
    if int(env("COST",0)):
        import cost_kernel,tensor
        tensor.auxiliary=cost_kernel.joint
        if int(env("COST"))==2:
            import hankel
            tensor.auxiliary=hankel.joint2
    info=setup(int(sys.argv[1]),(1-vis)/3)
    for name in sys.argv[2:]:
        data=np.load(name+'.npz')
        z,x=refine(info,data['z'],data['x'],int(env("STEPS",6)))
        np.savez(name+'_fix',x=x,z=z)
