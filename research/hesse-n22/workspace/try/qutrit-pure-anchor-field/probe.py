from point import *
from scipy.stats import qmc
def rays4(a,b,h,t):
    # q_i vertical angles 2atan(a),2atan(b), transverse length sin, azimuth.
    x=(2*a/(1+a*a))**2;y=(2*b/(1+b*b))**2
    r=(1-h*h)/(1+h*h)*complex((1-t*t)/(1+t*t),2*t/(1+t*t))
    return np.array([x,y,r.real,r.imag])
def rows(mode,k,seed):
    G=qmc.Sobol(d=4,scramble=True,seed=seed).random_base2(k)
    for i,(a,b,c,d) in enumerate(G):
        if mode=='r':
            yield (a/2,b/2,0.,0.,1 if i%2 else -1)
        elif mode=='o':
            yield (.0,.0,c,0.,1)
        elif mode=='phase':
            yield (a/2,a/2,0.,d,1 if i%2 else -1)
        elif mode=='disk':
            yield (a/2,a/2,c,d,1 if i%2 else -1)
        elif mode=='all':
            yield (a/2,b/2,c,d,1 if i%2 else -1)
        elif mode=='edge':
            yield (.5 if i%3==0 else .0 if i%3==1 else a/2,b/2,.0 if i%2 else c,d,1 if (i//2)%2 else -1)
def case(x):
    a,b,c,d,s=x
    R=rays4(a,b,c,d);R[2]*=s
    return R
def single(x):
    R=case(x)
    best=(-np.inf,0.,'')
    for p in [.00015,.00002,.000001,.0,.001]:
        v,U,(M,q,G,opt)=point(R,penalty=p)
        W=sum(np.trace(a).real if isinstance(a,np.ndarray)else a for a in U)
        h=min(1.,5000/W)
        if h<1.:
            v=np.linalg.eigvalsh(residual(q,G,[a*h for a in U])).min()
        if v>best[0]:best=v,W,str(opt.status)
        if v>.0003:break
    return [*x,*R,best[0],best[1]],best[2]
def scan(mode,k,seed):
    T=[];t0=time.perf_counter();low=np.inf
    for i,x in enumerate(rows(mode,k,seed)):
        z,stats=single(x)
        T.append(z)
        if z[-2]<low or z[-2]<=.0003:
            print("record",i,stats,np.round(z[5:9],8),z[-2:],flush=True)
            low=min(low,z[-2])
        if i%128==127:print("seen",len(T),"weak",sum(a[-2]<.0003 for a in T),"seconds",time.perf_counter()-t0,flush=True)
    np.savez(mode+'.npz',data=T)
if __name__=="__main__":scan(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))
