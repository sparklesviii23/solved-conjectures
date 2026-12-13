from tilt import *
def primal(y,r):
    X,h=frames(y)
    N=(X-np.array(y[4:6])@[1,1j])/h
    S=(X/h+np.roll(X/h,1))*.5
    D=(N-np.roll(N,1))*.5
    f=h/np.roll(h,1)
    return y[6]-r*np.abs(S)-np.sqrt((1-r*r)*(np.abs(D)**2+(1-y[6]**2)*(f+1/f-2)/4))
if __name__=="__main__":
    minim.__globals__["gaps"]=primal
    for r in [.04,.06,.072,.08,.10,.12,.15,.2]:minim(r,15)
