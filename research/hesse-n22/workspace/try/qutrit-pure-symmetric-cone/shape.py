from symmetric import *
def shape(v):
    x,r,t,a=v;b=(1-t)/2-a
    q=a*a*2*x*(1-x)*(1-r);w=a-alpha
    f=(w+np.sqrt(max(w*w-q,0)))/2
    D=t+b-a*(1-x)+f;E=b-a*x+f
    return np.r_[feasible([x,r,t,a,0,0])[np.r_[0,7:16]],w,w*w-q,D,E,D*E-a*a*x*(1-x)*(1+r)/2]
def run3(tag,count):
    G=make(np.load(tag+'.npz')['z'])
    b=1.
    rng=np.random.default_rng(128)
    def f(x):return G(np.r_[x,0,0])
    for j in range(count):
        v=rng.uniform([0,-1,.1,.1],[.637415,1,.4,.4])
        sol=minimize(f,v,bounds=[(.000001,.637415),(-1,1),(.025,.8),(alpha,.5)],method='SLSQP',constraints=[dict(type='ineq',fun=shape)],options=dict(ftol=1.e-11,maxiter=150))
        if min(shape(sol.x))<-1.e-7:continue
        if sol.fun<b:
            b=sol.fun;z=sol.x
            print(j,round(b,10),z,flush=True)
    print(tag,b,z,shape(z))
if __name__=="__main__":run3(sys.argv[1],int(sys.argv[2]))
