from fit import *
def face(v,n=2000):
    q=np.sqrt((1+2*v)/3);alpha=(1-v)/3
    rng=np.random.default_rng(952)
    # Include near-repeated vectors, singular boundary and edge optima.
    h=4*q*q*(1-q*q)
    a=np.linspace(0,1,n+1)
    X,Y=np.meshgrid(np.linspace(0,1,65),np.linspace(0,1,65))
    X=X.ravel();Y=Y.ravel()
    cases=[]
    for z in [a,a*a,a*a*a]:
        for y in [z,np.zeros_like(z),np.sqrt(z)]:
            hi=(np.sqrt(y*z)+np.sqrt((1-y)*(1-z)))**2
            lo=(np.sqrt(y*z)-np.sqrt((1-y)*(1-z)))**2
            for t in (np.maximum(h,lo),hi,np.maximum(h,1-y-z),np.maximum(h,(lo+hi)*.5)):
                cases.append(np.column_stack([z,y,t]))
    for z in [np.full_like(X,h),Y,np.maximum(h,(np.sqrt(X*Y)+np.sqrt((1-X)*(1-Y)))**2)]:
        cases.append(np.column_stack([X,Y,z]))
    for t in [a,1-a**2,h+(1-h)*a]:
        y=np.sqrt(rng.random(len(t)))*.12;x=y*rng.random(len(y))
        cases.append(np.column_stack([x,y,t]))
    x,y,z=np.sort(np.vstack(cases),axis=1).T
    b=1-x-y-z;r=2*np.sqrt(x*y*z)
    u=np.maximum(0,b-r);w=b+r
    keep=(w>=u-1.e-10)&(z>=h-1.e-11)&(z<=1+1.e-10)
    return np.vstack([np.column_stack([x,y,z,t,np.zeros_like(x)])[keep] for t in (u,w)])
def run(v,n=2000):
    P=np.vstack((sample(v,n,315,72),face(v,n)))
    print('training',len(P))
    ans=optimize(P,int(env('IT','42')))
    for seed in range(2):
        X=sample(v,n,191+seed,96)
        V,G=features(X)
        R=V@ans['z']
        for j,(_,B) in enumerate(G):
            M=ans['M'+str(j)]
            R+=B@(M@M.T).ravel()
        print('test',seed,'max',R.max(),'at',X[R.argmax()],flush=True)
    np.savez(env('SAVE','fit'),v=v,**ans)
if __name__=='__main__':run(float(sys.argv[1]),int(env('N','1500')))
