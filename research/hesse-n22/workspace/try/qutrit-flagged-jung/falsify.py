from exchange import *
from scipy.optimize import differential_evolution
def test(path):
    f=np.load(path+'.npz');r=np.round(f['coef'],6)
    opt=(int(f['n']),float(f['L']),str(f['md']))
    results=[]
    for it in range(40):
        g=np.random.default_rng(90000+it)
        n=25000
        # Bias towards the rim and the edges.
        t=np.exp(g.uniform(-5,np.log(12.89),n))
        e=g.uniform(0,.831,n)*np.minimum(1,t*g.uniform(.25,5,n))
        r0=1-np.where(g.random(n)<.6,0,g.random(n)**2)
        theta=g.uniform(0,2*np.pi,n);a,b=r0*np.cos(theta),r0*np.sin(theta)
        U=boundary(t,e,a,b)
        ex=np.stack([g.uniform(smin,smax,n),t,e,a,b],axis=-1)
        ex=ex[defect(*ex.T)<0]
        M=np.vstack([U,ex])
        val=face(matrices(M,*opt),r)@r/scale(M)
        T=tighten(M[pick(M,val,38)],r,opt)
        Q=face(matrices(T,*opt),r)@r/scale(T)
        i=Q.argmin()
        results.append((Q[i],T[i]))
        if it%5==0 or Q[i]<=0:print(it,Q[i],T[i],flush=True)
    print('worst',min(results,key=lambda x:x[0]),flush=True)
if __name__=='__main__':test(sys.argv[1])
