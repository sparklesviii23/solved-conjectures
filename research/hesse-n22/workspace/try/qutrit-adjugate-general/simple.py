from probe import *
def simple(n,u,r=None,qmin=.0, precise=1):
    d=n-1/3
    if precise:
        top=n/3+np.sqrt(d/6)*(2/3+np.sqrt(d/6))
    else:top=2*n/3
    F=np.maximum(.75*n+4.5*(n-2*top)*u,2*n/3)
    q=np.maximum(.375+22.5*u*u,qmin)
    c=T+C*(q-T*T)
    var=(q-c*c).clip(0)
    L=d/16 if r is None else r/16
    A=(1-n)*np.sqrt(v+(1-v)/3)
    E=c-.5*np.sqrt(var*L)-.5*L
    return F+A*E-v*v*(1+L)
if __name__=='__main__':
    n=np.arange(.33334,1,.001)
    u=np.linspace(5/486,.166666,301)
    for k in [0,1]:
        R=simple(n[:,None],u[None,:],precise=k)
        print(np.min(R),n[np.argmax(R.min(1)<0)],n[np.nonzero(R.min(1)<0)[0][-1]])
        for i in [0,5,20,50,100,150,250,375,500,630]:
            print(round(n[i],3),round(R[i].min(),6),round(u[R[i].argmin()],5))
