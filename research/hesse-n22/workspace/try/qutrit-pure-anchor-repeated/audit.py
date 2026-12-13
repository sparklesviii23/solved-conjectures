"""Floating reconstruction of the 435 generic terms on coincident rays."""
from features import *
from nets import F,values,Z
z=np.array([float(i) for i in Z])
rng=np.random.default_rng(42)
err=0.
worst=0.
for u,q,t,p in rng.random((100,4)):
    w=4*u/3;x=w*w/(1+w*w)
    a=p/2;b=(1-t)/2-a;c=.25*np.sqrt(q)*np.exp(2j*np.pi*u)
    X=np.array([t,a,b,c.real,c.imag,a,b,c.real,c.imag])
    M=np.einsum("i,ijk->jk",z,profile((x,x,1.,0.),5,6,2,1))
    y=values(*map(F,[u,q,t,p,0]))[0]
    err=max(err,abs(float(y)/(1+w*w)**5-X@M@X))
    # No feasibility required for this quadratic comparison.
    Y=X.copy();Y[5:]=rng.normal(size=4)
    T=Y.copy();T[1:5]=T[5:]
    worst=min(worst,Y@M@Y-.5*(X@M@X+T@M@T))
print("diagonal expansion error",err,"comparison minimum or zero",worst)
assert err<2.e-12 and worst>=-2.e-12
