import numpy as np
from scipy.optimize import minimize_scalar
c=np.cos(np.pi/9);a=(5-4*c)/18
def geom(d):
    w=np.exp(1j*d);z=w**-3
    T=np.array([[-.5,.5],[w*w/np.sqrt(2),w.conjugate()/np.sqrt(2)]])
    L=np.array([2**.5*(1-w.conjugate()),-1])/3
    R=np.outer(L,L.conj())-a*np.eye(2)
    return z,T,R
def co(d):
    z,T,R=geom(d)
    m=np.linalg.inv(T)
    B=m@R@m.conj().T
    return np.array([B[0,0].real,B[0,1].real,B[0,1].imag])
def ops(d):
    z,T,R=geom(d)
    return np.array([[1,z.real,0,0,0,0],[0,0,1,z.real,z.real,(z*z).real],[0,0,0,z.imag,-z.imag,(z*z).imag]])
def ext(d):
    return np.column_stack([ops(d),np.array([np.cos(3*d)**2,0,0])])
def tang(q=0.):
    d=np.pi/9;h=1e-5
    def deriv(f):return (f(d+h)-f(d-h))/(2*h)
    L=np.vstack([ext(d),deriv(ext),[1,-1,-1,1,1,-1,1]])
    b=np.r_[co(d),deriv(co)+q*co(d),0.]
    return np.linalg.solve(L,b)
def M(d,h):
    z,T,R=geom(d);u,b,c=ext(d)@h[:7]
    return T@np.array([[u,b+1j*c],[b-1j*c,u]])@T.conj().T
def test(h):
    print(h)
    for d in np.linspace(0,np.pi/3,13):
        z,T,R=geom(d)
        F=M(d,h)
        def f(t):return np.linalg.eigvalsh(F-t*R)[0]
        res=minimize_scalar(lambda t:-f(t),bounds=(0,4),method='bounded',options={'xatol':1.e-12})
        print("d",round(d,4),"cos",round(z.real,4),"ev",np.round(np.linalg.eigvalsh(F),5),"tr",round(F.trace().real,6),"best",round(max(-res.fun,f(0)),7),"at",round(res.x,5))
if __name__=="__main__":
    import sys
    test(tang(float(sys.argv[1])))
