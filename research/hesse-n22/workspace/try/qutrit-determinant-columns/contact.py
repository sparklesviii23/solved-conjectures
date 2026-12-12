from mesh import *
import mesh
def generate(v,n):
    rng=np.random.default_rng(413)
    q=np.sqrt((1+2*v)/3);f=1-q*q
    extra=[]
    for a in [.25,.8,4,50]:
        x=rng.dirichlet([a,a,a],n)
        x=x[x.max(axis=1)<1-1.e-10]
        extra.append(x)
    w=np.linspace(0,1,1601,endpoint=False)
    extra.append(np.column_stack([w,(1-w)/2,(1-w)/2]))
    extra.append(np.column_stack([w[1:],1-w[1:],0*w[1:]]))
    h=np.vstack(extra)
    u=np.sqrt(1-h)
    z=np.roll(u,1,axis=1);y=np.roll(u,2,axis=1)
    j=np.roll(h,1,axis=1);k=np.roll(h,2,axis=1)
    p=np.sqrt(h.prod(axis=1))
    for m in (-1,1,rng.uniform(-1,1,len(h))):
        x=(f*q*q*h*(y+z)**2+f*f*j*k+2*q*f**1.5*(y+z)*(p*m)[:,None])/(y*z)**2
        d=(q**3+(2*f**1.5*p*m-q*f*(u*h).sum(axis=1))/u.prod(axis=1))**2
        yield np.column_stack((np.sort(x,axis=1),d,0*d))
def union(v,n):
    return np.vstack([face(v,n),*generate(v,n)])
if __name__=='__main__':
    mesh.face=union
    run(float(sys.argv[1]),int(env('N','1500')))
