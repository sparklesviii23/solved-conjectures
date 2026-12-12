"""Numerical checks of the finite polygon oracle, not a certificate."""
from fiber import *
from master import Grid
from scipy.optimize import minimize_scalar
def trial(v=.75,lo=.4,n=6,m=180):
    rng=np.random.default_rng(42)
    g=poly(Grid(19,np.linspace(1/(3*n),1/3,n),np.unique(np.r_[lo*np.geomspace(1,3/(1-v)-2,n+1),1]),lo=lo,v=v))
    print('sampled',g.cnt.size,'empty',(g.cnt==0).sum(),'max vertices',g.cnt.max())
    a,b,c=rng.normal(size=(3,*g.x.shape));w=rng.uniform(0,5,g.x.shape)
    d,Y,Z,Q=maximum(g,a,b,c,w)
    err=0.;pos=0.
    cand=np.argwhere(g.cnt)
    for i,j in cand[rng.choice(len(cand),m,replace=False)]:
        n=g.cnt[i,j]
        vs=[]
        s,t=g.s[g.i[i]],g.s[g.j[i]];x=g.x[i,j]
        for k in range(n):
            def obj(h):
                y,z=(f[k-1,i,j]*h+f[k,i,j]*(1-h) for f in [g.y,g.z])
                return -(a[i,j]+b[i,j]*y+c[i,j]*z+w[i,j]*qcost(x,s*y,t*z))
            result=minimize_scalar(obj,bounds=(0,1),method='bounded',options={'xatol':1.e-12})
            vs.extend([-obj(0),-obj(1),-result.fun])
        err=max(err,abs(max(vs)-d[i,j]))
        pos=max(pos,min(Y[i,j],Z[i,j]))
    print('max edge difference',err,'positive interior coordinate',pos)
    assert err<1.e-8
if __name__=='__main__':trial()
