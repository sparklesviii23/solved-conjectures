"""Only triples touching the pure price are mandatory in the initial test."""
from hunt import pack,polar,minimize
import game
from game import I,np,sys
def pieces(r):
    A=pieces0(r)
    A[0]=0
    A[0,0,0,0]=1
    return A
pieces0=game.pieces
game.pieces=pieces
game.dual=lambda r,A:np.einsum("ndij,nd->nij",pieces(r),np.reshape(A,(-1,4)))
def val(x,t,allslots=False,pen=0,view=False):
    a=x[-1];b=t-a
    U,back=polar(x[:-1])
    D=np.sqrt([1,1-a,1-b])
    X=U*D
    weights=np.linalg.norm(X,axis=1)**2
    r=np.vstack([I[1],X/np.sqrt(weights[:,None])])
    if view:return a,b,weights,r
    v,g,A,Y=game.game(r,range(6) if allslots else [0],al=(1-.79313)/3,grad=True)
    d=g[1:]/np.sqrt(weights[:,None])
    gap=np.minimum(weights-.1295,0)
    v-=pen*(gap@gap)
    d-=4*pen*X*gap[:,None]
    h=np.real(np.sum(U.conj()*d,axis=0))
    return -v,-np.r_[pack(back(d*D)),.5*(h[2]/D[2]-h[1]/D[1])]
def find(t,seed,count,it,allslots,pen=0):
    gen=np.random.default_rng(seed)
    best=-99
    fn='p%d%s'%(round(t*1000),('a' if allslots else 'r'))
    for i in range(count):
        z=gen.normal(size=(2,5,3))
        if i%5==1:z[1]=0
        x=np.r_[z.ravel(),gen.uniform(t/2,t)]
        sol=minimize(val,x,args=(t,allslots,pen),jac=True,method='L-BFGS-B',bounds=[(None,None)]*30+[(t/2,t)],options=dict(maxiter=it,maxls=15,ftol=1.e-10,gtol=1.e-6))
        a,b,w,r=val(sol.x,t,view=True)
        s,J,p,d=game.game(r,range(6) if allslots else [0],al=(1-.79313)/3)
        print(fn,i,round(-sol.fun,9),round(s[-1],9),np.round([a,b],5),w.round(4),sol.nit,flush=True)
        if -sol.fun>best:
            best=-sol.fun
            np.savez(fn+'.npz',s=s,J=J,r=r,u=w,a=a,b=b,x=sol.x,A=game.dual(r,s[:24]))
def check():
    gen=np.random.default_rng(99)
    x=np.r_[gen.normal(size=30),.21]
    for k in [0,1]:
        t=.31;v,g=val(x,t,k)
        for h in gen.normal(size=(3,31)):
            d=[(val(x+e*h,t,k)[0]-val(x-e*h,t,k)[0])/(2*e) for e in [1.e-4,2.e-5,1.e-5]]
            print('gradient',k,h@g,d,flush=True)
            assert abs(np.median(d)-h@g)<2.e-3
if __name__=="__main__":
    if len(sys.argv)==1:check()
    else:
        K,seed,count,it,pen,*T=sys.argv[1:]
        for t in T:find(float(t),int(seed),int(count),int(it),int(K),float(pen))
