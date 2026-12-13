from symmetric import *
def cheb(x,n):
    l=[1,x]
    while len(l)<n:l.append(2*x*l[-1]-l[-2])
    return np.array(l[:n])
def build(z):
    C=z[:135].reshape(5,27)[:,:21].reshape(5,7,3)
    P=mix(8)
    M=-np.einsum('ki,lk,kj->lij',P,z[135:327].reshape(3,64),P)
    P=mix(3)
    H=-np.einsum('ki,lk,kj->lij',P,z[327:].reshape(12,9),P)
    J=[i-2*j for i in range(3,7)for j in range(i//2+1)]
    def test(v):
        X,Y,phi,t,a,b,c,l,k,o=v
        d=1-t-a-b-c
        x=np.cos(X)**2;y=np.cos(Y)**2;r=np.cos(phi)
        L=cheb(2*x/.637415-1,5);R=cheb(2*y/.637415-1,5)
        T=cheb(r,7);g=np.array([t,a,b,0]);p=np.array([t,c,d,0])
        F=np.array([x-1/3,np.cos(X)*np.sin(X)*r,(1-x)/2])
        G=np.array([y-1/3,np.cos(Y)*np.sin(Y)*r,(1-y)/2])
        m=[t*t,t*a,t*b,a*a,a*b,b*b,0.]
        n=[t*t,t*c,t*d,c*c,c*d,d*d,0.]
        q=np.concatenate([g,L[1]*g]);w=np.concatenate([p,R[1]*p])
        return (np.einsum('ijk,i,j,k',C,L,m,G)+np.einsum('ijk,i,j,k',C,R,n,F)+np.array([r,.5,T[2]])@(q@M@w)
                +T[J]@(g[:3]@H@p[:3]))
    return test
def feasible2(v,eps=0.):
    X,Y,phi,t,a,b,c,l,k,o=v
    d=1-t-a-b-c
    L=[np.array([t,0,0,0,0]),np.array([a*np.sin(X)**2,a*np.cos(X)**2,-a*np.sin(X)*np.cos(X),0,b]),
       np.array([c*np.sin(Y)**2,c*np.cos(Y)**2,-c*np.sin(Y)*np.cos(Y)*np.cos(phi),-c*np.sin(Y)*np.cos(Y)*np.sin(phi),d])]
    vals=[]
    Y=np.array([l,alpha-b-d+eps-l,k,o,0])
    def test(W,g):
        i,j,h,m,_=W
        u=i+g;w=j+g
        vals.extend([u,w,u*w-h*h-m*m])
    for i in range(3):
        test(L[i]-Y,-L[i][-1])
        for j in range(3):
            if i==j:continue
            g=(V+alpha)*(L[j][0]+L[j][1]+L[j][4])-alpha*(L[i][0]+L[i][1]+L[i][4])
            test(L[i]-L[j],g)
            vals.append(L[i][-1]-L[j][-1]+g)
    return np.array([d]+vals)
def jac(f):
    def compute(x):return np.array([np.imag(f(x+1.e-20j*v)) for v in np.eye(len(x))]).T*1.e20
    return compute
def run2(key,N):
    from features import profile
    z=np.load(key+'.npz')['z']
    f=build(z);rng=np.random.default_rng(42)
    best=1.e6;tol=np.arccos(np.sqrt(.637415))
    xmin=None
    for i in range(N):
        v=np.array([1.,1.,np.pi,.124,.416,.022,.416,.124,0,0])
        if i:
            v[:2]=rng.uniform(tol,np.pi/2,2)
            v[2]=rng.uniform(0,np.pi)
            v[3:7]=rng.dirichlet([3,5,1,5,1])[:4]
        if i<20:
            X,Y,phi,t,a,b,c,l,k,o=v
            d=1-t-a-b-c
            z0=np.array([t,a,b,0,0,c,d,0,0])
            m=profile((np.cos(X)**2,np.cos(Y)**2,np.cos(phi),np.sin(phi)),5,6,2,1)
            val=z@np.einsum("ijk,j,k->i",m,z0,z0)
            assert abs(f(v)-val)<1.e-7,(v,val,f(v))
        sol=minimize(f,v,jac=jac(f),method="SLSQP",bounds=[(tol,np.pi/2)]*2+[(0,np.pi)]+[(0,.9)]*4+[(-1,1)]*3,constraints=[dict(type='ineq',fun=feasible2,jac=jac(feasible2))],options={'ftol':1.e-12,'maxiter':160})
        if min(feasible2(sol.x))< -1.e-7:continue
        if sol.fun<best:
            xmin=sol.x;best=sol.fun
            print("record",i,best,sol.x,flush=True)
    print("minimum",key,best,xmin,feasible2(xmin))
if __name__=="__main__":run2(sys.argv[1],int(sys.argv[2]))
