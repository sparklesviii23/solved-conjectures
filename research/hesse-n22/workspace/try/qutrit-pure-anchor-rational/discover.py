from nets import *
import numpy as np
from scipy.optimize import linprog
import time,json
nshape=tuple(k+1 for k in degree)
def halves(Y,j):
    X=np.moveaxis(Y.reshape((-1,)+nshape),j+1,-1)
    a=np.empty_like(X);b=np.empty_like(X)
    for k in range(X.shape[-1]):
        a[...,k]=X[...,0];b[...,X.shape[-1]-1]=X[...,-1]
        X=(X[...,1:]+X[...,:-1])>>1
    return tuple(np.moveaxis(h,-1,j+1).reshape(Y.shape) for h in (a,b))
prec=10**14
def attempt(Y):
    F=Y.astype(float)/O
    scale=abs(F).max(axis=1)
    h=F/np.maximum(scale[:,None],1.e-14)
    n=len(F)
    # A finite set of supporting controls then add the worst missing one.
    idx=np.unique(np.r_[h.argmin(axis=1),h.mean(axis=0).argmin()])
    for _ in range(24):
        r=linprog(np.r_[np.zeros(n),-1.],A_ub=np.c_[-h[:,idx].T,np.ones(len(idx))],b_ub=np.zeros(len(idx)),A_eq=np.r_[np.ones(n),0][None],b_eq=[1.],bounds=[(0,None)]*n+[(None,None)],method='highs',options={'dual_feasibility_tolerance':1.e-9,'primal_feasibility_tolerance':1.e-9})
        assert r.success
        z=r.x[:-1]/np.maximum(scale,1.e-14)
        g=z@F
        if g.min()>1.e-11:
            y=np.rint(z/z.max()*prec).astype(np.int64)
            if np.min(y@F)>0.00001:
                return [[int(i),int(y[i])]for i in np.flatnonzero(y>0)],None
        if r.x[-1]<1.e-10:break
        i=g.argmin()
        if i in idx:break
        idx=np.unique(np.r_[idx,i])
    if r.success:
        z=r.x[:-1]/np.maximum(scale,1.e-14)
        w=-r.ineqlin.marginals
        pts=np.array(nodes)[idx]/np.array(degree)
        t=(w@pts)
        var=(w@((pts-t)**2))
        return None,(z@F,var)
    return None,None
def solve(delta,dst,rule):
    t0=time.perf_counter()
    root=np.array(net(F(delta)),dtype=np.int64)
    assert np.abs(root).max()<2**62
    for j in range(4):
        for x,y in zip(halves(root,j),zip(*(split(g,j)for g in root.tolist()))):
            assert np.array_equal(x,y)
    stats=np.zeros(4,dtype=int);mx=0
    def search(Y,dep,loc=(0,0,0,0)):
        nonlocal mx
        k=sum(dep);mx=max(mx,k)
        stats[0]+=1
        if stats[0]%500==0:print(stats,mx,dep,time.perf_counter()-t0,flush=True)
        if Y[0].min()>=0:stats[1]+=1;return 0
        ok=np.flatnonzero(Y[1:].min(axis=1)>0)
        if len(ok):stats[2]+=1;return int(ok[0]+1)
        if (Y.max(axis=0)<=0).any():t,g=None,None
        else:t,g=attempt(Y)
        if t is not None:stats[3]+=1;return t
        if k>=128:
            print("blocked",np.array(loc)/2.**np.array(dep),Y[:,0]/O,flush=True)
            raise ValueError("undecided")
        j=np.argmin(dep)
        if rule and g is not None:
            v=g[0].reshape(nshape)
            d=np.array([max(abs(np.diff(v,axis=l,n=2)).max(initial=0.),1.e-16)*degree[l]**2 for l in range(4)])
            e=g[1]
            score=(1.e-4+e)**.5*np.sqrt(d)
            if rule==2:score=np.sqrt(e+.001)*2.**(-np.array(dep))
            if rule==3:score=np.sqrt(e+.001)*np.sqrt(d)*2.**(-np.array(dep))
            if max(dep)-min(dep)<=6:j=np.argmax(score)
        j=int(j)
        dd=dep.copy();dd[j]+=1
        return [j,*[search(X,dd,[2*x+h if i==j else x for i,x in enumerate(loc)]) for h,X in enumerate(halves(Y,j))]]
    code=search(root,[0]*4)
    print("solved",delta,dst,stats,mx,time.perf_counter()-t0)
    Path(dst+'.json').write_text(json.dumps([delta,code],separators=(',',':'))+'\n')
if __name__=="__main__":solve(sys.argv[1],sys.argv[2],int(sys.argv[3]))
