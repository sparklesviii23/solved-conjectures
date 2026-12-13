from volume import *
from hunt import pack,polar,minimize
def val(y,e,low=0.1,pen=1.):
    X,back=polar(y)
    u=norm(X)**2
    r=X/np.sqrt(u[:,None])
    v,g=stress(r,u,probs(r,u,e),grad=e)
    h=np.minimum(0,u-low)
    return v+pen*(h@h),pack(back(g+4*pen*h[:,None]*X))
def check():
    gen=np.random.default_rng(12843)
    y=gen.normal(size=36)
    for e in [1,1.5,2,4]:
        v,g=val(y,e)
        for h in gen.normal(size=(2,len(y))):
            d=[(val(y+eps*h,e)[0]-val(y-eps*h,e)[0])/(2*eps) for eps in [3.e-4,1.e-4,5.e-5]]
            print("gradient",e,h@g,*d)
            assert abs(np.median(d)-h@g)<5.e-4
def attack(tag,e,count,it,seed,n,low=.1295,pen=3.):
    gen=np.random.default_rng(seed)
    t=time.perf_counter();best=99.
    for j in range(count):
        y=gen.normal(size=6*n)
        if j%5==1:y[3*n:]=0.
        if j%5==2 and n==6:
            _,r,u=list(known())[1]
            y=pack(r*np.sqrt(u[:,None]))+.02*y
        if j%5==3 and n==6:
            _,r,u=list(known())[0]
            y=pack(np.vstack([r*np.sqrt(u[:,None]),r[-1]]))+.1*y
        try:
            res=minimize(val,y,args=(e,low,pen),method='L-BFGS-B',jac=True,options=dict(ftol=5.e-11,gtol=1.e-6,maxiter=it,maxls=15))
        except (ValueError,ArithmeticError) as err:
            print("skip",j,err,flush=True)
            continue
        X,_=polar(res.x)
        u=norm(X)**2
        r=X/np.sqrt(u[:,None])
        v,A,x,m=stress(r,u,probs(r,u,e))
        print(j,round(res.fun,9),round(v,9),np.sort(u).round(5),res.nit,round(time.perf_counter()-t,2),flush=True)
        if res.fun<best:
            best=res.fun
            np.savez(tag+".npz",r=r,u=u,A=A,x=x,m=m,e=e,v=v)
    print("best",tag,e,best)
if __name__=="__main__":
    if len(sys.argv)==1:check()
    else:attack(sys.argv[1],float(sys.argv[2]),*map(int,sys.argv[3:7]),*map(float,sys.argv[7:]))
