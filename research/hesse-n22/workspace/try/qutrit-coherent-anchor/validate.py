from potential import *
import sys
def weight(w=None):
    if w is None or w=='fit':return np.load('last.npy')
    if w=='round':return np.array([-.0006,-.0005,0,-.0238,0,0,.0200,0,0,0,0,0])
    if w=='theory':return np.array([0.,0.,0.,-2*D,0,0,.02,0,0,0,0,0])
    return np.load(w+'.npy')
def frame(X):
    u,s,w=np.linalg.svd(X,full_matrices=False)
    A=u@w
    return normalize(A),norm(A)**2
def structured(N=100,seed=555):
    g=np.random.default_rng(seed)
    for it in range(N):
        y=g.normal(size=(6,3))+1j*g.normal(size=(6,3))
        V=n.F.T[[0,1,2,3,4,4]].copy()
        a=np.array([.5]*4+[1.,0.])
        if it%6==0:
            V[-1]=normalize(y[-1])
        elif it%6==1:
            j=it//6%5
            z=g.random()
            V[-1]=V[j]
            a[-1]=a[j]*z;a[j]*=1-z
        elif it%6==2:
            V=np.vstack([I,y[3:]])
            a=np.array([1.,1.,1.,0.,0.,0.])
        elif it%6==3:
            V[:4,:2]=y[:4,:2]
            V[-1]=normalize(y[-1])
            a[-1]=g.random()
        elif it%6==4:
            V=y.copy()
            a=g.exponential(size=6)
        elif it%6==5:
            V[:4,:2]=y[:4,:2]
            a[-1]=g.random()
        z=10**g.uniform(-5,-.5)
        r,a=frame(V*np.sqrt(a[:,None])+z*y/3)
        yield "structured%d"%it,r,a
def test(w,rows):
    worst=(-10,None)
    failures=[]
    count=0
    for name,r,a in rows:
        inter=np.array([B(r,a,k,w) for k in range(len(r))])
        assert norm(a@inter)<1.e-7 and pseudo(r,a)
        highest=-100
        for k in range(len(r)):
            t=Trial(r,a,k)
            val,info=t.solve(w,steps=22,threshold=-.0002)
            count+=1
            if val>highest:highest,wk=val,k
            if val>0:
                low=info[0]-w@info[1]
                failures.append((name,r,a,k,val,low,info[-1]))
                print("possible",name,k,"UB",val,"cut",low,"weights",a.round(4),flush=True)
        if highest>worst[0]:worst=highest,(name,wk)
    print("solves",count,"positive",len(failures),"worst",worst,flush=True)
    return failures
if __name__=='__main__':
    from itertools import chain
    w=weight(sys.argv[1])
    N=int(sys.argv[2]) if len(sys.argv)>2 else 120
    failures=test(w,chain(flagsets(),testsets(n=80),structured(N)))
    if failures:np.savez(sys.argv[1]+'fails.npz',r=np.array([z[1] for z in failures]),a=np.array([z[2] for z in failures]),k=[z[3] for z in failures])
