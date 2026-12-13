from tilt import *
def freetest(y,r):
    X,h=frames(y)
    s=y[6]*h
    S=X[:,None]+X[None,:]
    D=X[:,None]-X[None,:]
    t=s[:,None]+s[None,:]
    d=s[:,None]-s[None,:]
    # sample directions in world coordinates plus exact near-optimal candidates
    A=(t*S-d*D)/2
    unit=lambda X:X/np.maximum(np.abs(X),1.e-10)
    E=np.exp(np.arange(32)*2j*np.pi/32)
    e=np.concatenate([np.broadcast_to(E,(3,3,len(E))),unit(A)[:,:,None]],axis=2).conj()
    ux=(S[:,:,None]*e).real
    vx=(D[:,:,None]*e)
    return ((t[:,:,None]-r*ux)**2-(vx.real-r*d[:,:,None])**2-(1-r*r)*vx.imag**2).ravel()
if __name__=="__main__":
    minim.__globals__["gaps"]=freetest
    for r in [.02,.04,.06,.072,.08,.10,.12,.15,.2,.22,.26,.29,.32,.38,.45,.48,.5]:minim(r,10)
