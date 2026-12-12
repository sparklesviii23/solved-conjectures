"""Biquadratic, universally balanced polynomial map on a single 3 by 3 matrix."""
import numpy as np
I=np.eye(3)
def tr(X):
    return np.trace(X,axis1=-1,axis2=-2).real
def star(X):
    return X.swapaxes(-1,-2).conj()
def P(v):
    return v[...,None]*v[...,None,:].conj()
def cof(Y):
    return np.cross(Y[...,[1,2,0]],Y[...,[2,0,1]],axis=-2).conj()
def channel(Y,plain=False):
    """Columns are labelled by the final matrix axis. Return three output effects."""
    v=Y.swapaxes(-1,-2)
    if plain:return P(v)
    B=Y@star(Y)
    L=star(Y)@Y
    a=tr(B)[...,None,None]/3
    H=B-a*I
    G=L-a*I
    HH=H@H
    tau=tr(HH)[...,None,None]
    g=G.diagonal(axis1=-2,axis2=-1).real[...,None,None]
    gg=(G@G).diagonal(axis1=-2,axis2=-1).real[...,None,None]
    slack=((8*tau*I-7*HH)[...,None,:,:]-7*gg*I+2*g*H[...,None,:,:])/21
    return a[...,None,:,:]*P(v)+P(cof(Y).swapaxes(-1,-2))+slack
def scale(Y):
    B=Y@star(Y)
    a=tr(B)/3
    H=B-a[...,None,None]*I
    return 2*a*a+13*tr(H@H)/42
def test():
    rng=np.random.default_rng(763)
    X=rng.normal(size=(500,3,3))+1j*rng.normal(size=(500,3,3))
    X[:100,2,:]=0
    X[:50,1,:]=0
    X[:5]=0
    U=np.linalg.qr(X)[0]
    X[400:]=U[400:]
    T=channel(X)
    s=scale(X)
    Z=cof(X)
    H=X@star(X)
    slack=T-tr(H)[:,None,None,None]*P(X.swapaxes(-1,-2))/3-P(Z.swapaxes(-1,-2))
    bound=max(np.max(abs(tr(T)-s[:,None])),np.max(abs(T.sum(1)-s[:,None,None]*I)))
    floor=np.min(np.linalg.eigvalsh(slack))
    err=np.max(abs(T[400:]-2*P(U[400:].swapaxes(-1,-2))))
    print('500 matrices including deficient ranks and unitaries')
    print('max balance error',bound,'min slack eigenvalue',floor,'max unitary error',err)
    assert max(bound,-floor,err)<1e-10
    print('PASS')
if __name__=='__main__':test()
