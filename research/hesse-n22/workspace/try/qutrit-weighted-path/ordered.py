from tilt import *
def ordered(y,r):
    X,h=frames(y)
    z=np.exp(2j*np.arcsin(r))
    D=np.abs(X-z*np.roll(X,-1))**2
    den=h+np.roll(h,-1)
    return y[6]**2*den**2-D
if __name__=="__main__":
    minim.__globals__["gaps"]=ordered
    for r in [.04,.05,.06,.072,.10,.12]:minim(r,15)
