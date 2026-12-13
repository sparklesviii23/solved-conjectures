from phases import *
def assess(r,u,e=2.):
    J=triples(len(r));w=probs(r,u,e)
    jj=w>1.e-10
    p=w[jj];B=r[J[jj]]
    from scipy.optimize import minimize
    def f(a,L):
        z,d,y=np.linalg.svd(a[:,None]*L)
        g=np.einsum('ij,ij->i',(z@y).conj(),L).real
        return float(sum(d)),g.copy()
    vals=[];aa=[]
    for L in B:
        c=minimize(f,np.ones(3)/3,args=(L,),jac=True,method='SLSQP',bounds=[(0,.5)]*3,constraints=[dict(type='eq',fun=lambda a:sum(a)-1,jac=lambda a:np.ones(3))],options=dict(ftol=5.e-13,maxiter=50))
        assert c.success
        vals.append(c.fun**2)
        aa.append(c.x)
    val=p@np.array(vals)
    return 1-1.5*(1-val),np.array(aa)
def projected(z):
    h=(z.sum(axis=1)-1)/3
    x=z-h[:,None]
    return np.maximum(x,0)/np.maximum(x,0).sum(axis=1)[:,None]
def solve(r,u,step=.22,it=100):
    J=triples(len(r));w=probs(r,u,2)
    jj=w>1.e-10
    p=w[jj];B=r[J[jj]]
    a=np.full((len(B),3),1/3)
    v=a;t=1.
    best=np.ones(len(B));opt=a.copy()
    for i in range(it):
        U,d,V=np.linalg.svd(v[:,:,None]*B)
        g=np.einsum('tij,tij->ti',(U@V).conj(),B).real
        h=d.sum(axis=1)
        use=h<best
        opt[use]=v[use]
        best[use]=h[use]
        y=projected(v-step*g)
        t1=(1+np.sqrt(1+4*t*t))/2;v=y+((t-1)/t1)*(y-a);a=y;t=t1
    return 1-1.5*(1-p@(best**2)),opt
def test(group,compare=True):
    worst=10;small=10
    for name,r,u in group:
        v,a=solve(r,u)
        if compare:
            w,b=assess(r,u)
            print(name,'raw',w,'fast',v,'diff',v-w,flush=True)
        nu=u@(abs(r@r.conj().T)**4)@u/9-1/6
        if nu>1.e-7:small=min(small,(v-(1+4*np.cos(np.pi/9))/6)/nu)
        if v<worst:
            who=name;worst=v
    print('worst',who,worst,'gain',small,flush=True)
if __name__=="__main__":
    test(known())
    for i in range(6,10):test(corpus(i),i==6)
