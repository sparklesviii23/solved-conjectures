from simple import *
def pe(n,q,u,qmin=0,bfac=1,R=(1+2*v)/3):
    d=n-1/3
    top=n/3+np.sqrt(d/6)*(2/3+np.sqrt(d/6))
    # q is the variance along the diagonal line.
    F=np.maximum(.75*n+4.5*(n-2*top)*u,(.75-4.5*(q/18+1/432-(q-1/12)**2/27))*n)
    z=np.maximum(.375+22.5*u*u,qmin)
    c=T+C*(z-T*T)
    var=(z-c*c).clip(0)
    L=d*(3*q-9*q*q)/4*bfac
    A=(1-n)*np.sqrt(v+(1-v)*(n+1)/4)
    E=c-.5*np.sqrt(var*L)-.5*L
    return F+A*E-v*v*(1+L)
if __name__=='__main__':
    us=np.linspace(0,1,100)
    q=np.linspace(0,1/3,100)[:,None]
    u0=1/54-2/9*q+1.5*q*q
    u=u0+us*(1/6-u0)
    for n in [.33334,.338,.345,.35,.36,.38,.4,.425,.45,.5,.55,.6,.65,.7,.75,.8,.85,.9,.95,1]:
        R=pe(n,q,u,qmin=931/2376)
        a,b=np.unravel_index(R.argmin(),R.shape)
        print(n,round(R.min(),6),round(q[a,0],4),round(u[a,b],5))
