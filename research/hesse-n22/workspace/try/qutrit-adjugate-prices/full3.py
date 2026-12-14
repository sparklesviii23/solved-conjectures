from scout import *
def budget(d,r,p,rel=False):
    rt=np.sqrt(2/3);t=rt*d; q=v+al
    delta=d/np.sqrt(54)*p
    beta=1-(q+al)*t/v-1.5*q*q*t*t/(v*(v-(q+al)*t))
    corr=(q+2*al)**2/(24*v**2*max(beta,.001))
    g=al*q/v*(1+3*al/v*delta+d*d*corr+3*(al*t)**2/(v*(v-(q+al)*t)))
    R0=3*q;R=R0+g*d*d;B0=1.5*(3*q-1);C0=B0*B0-2.25
    b=(3*g-1)/2;B=B0+d*d*b
    tau=3+d*d*(-6*delta+d*d/4)
    cu=b*(B+B0)+.75*(6*delta-d*d/4);c=C0+cu*d*d
    u=-.5+delta
    room=4.5*(g+R*(2*u+d*d*u*u))-(c+C0)*cu
    # coefficient basis X/d and sqrt(6)*tf(X^2)/d^2
    v0=2-delta*d*d;v1=-(3-d*d/2)*d/np.sqrt(6)
    w0=(B*(R-2)-c/3)/2; w1=-B*d/np.sqrt(6)/2
    def norm(a,b):return np.sqrt((a+b*p)**2+(1-p*p)*b*b)
    def mix(y):return norm(v0-y*w0,v1-y*w1)
    A=mix(0);W=norm(w0,w1);M=mix(1);T=mix(3);J=3*mix(7/3)
    ca=min(1/3,1/12+r)
    E2=(1/3+ca)*M*M+2*(1/3+ca)*W*W
    ft=T*T*ca
    g2=(E2+ft)/12+r*(T*T/9+A*A/18)+(2/3)*r*r*A*A
    m=(J*np.sqrt(ca)/12+np.sqrt(2*E2/3)*r)**2
    u0=M*np.sqrt(1/3+max(0,1/12-r)/2)
    sub=max(0,u0/12-r*np.sqrt(E2))**2
    gmax=rt*(A+2*W)
    sig=4.5*min(g2,.75*g2+gmax*np.sqrt(g2)*r)+13.5*m-27*sub
    e=norm(R-2,-d/np.sqrt(6))/2
    var=e*e/4
    rem=np.sqrt(6)*d*e*e/2
    m0=c*9*(tau/3-2*d*A/np.sqrt(6))
    BM=max(r*r,1/6-4*r/np.sqrt(30));BN=1.5*r*r
    mt=m0+108*R*(1+d*d*u)**2*(BM+BN)
    sig=min(sig,6*(M+2*W)**2)
    svar=4.5*(1+3*(1/6+min(np.sqrt(5/6)*r,1/6)))
    net=room-2*c*var+mt*(r/d)**2-(np.sqrt(sig)+np.sqrt(svar)*tau/3*(r/d)+rem)**2/(1-t)
    if rel:print('params',d,round(r,5),round(p,4),'room',round(room,6),'var',round(2*c*var,5),'mt',round(mt,3),'sig',round(sig,5),'rem',round(rem,5),'net',round(net,7))
    return net
if __name__=='__main__':
    from scipy.optimize import differential_evolution
    for d in [.00001,.001,.005,.01,.025,.05,.075,.1,.125,.15,.175,.2,.225,.25,.275,.3,.4]:
        sol=differential_evolution(lambda z:budget(d,*z),[(0,.409),(-1,1)],seed=22,tol=1.e-7)
        budget(d,*sol.x,True)
