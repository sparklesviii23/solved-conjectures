import numpy as np
rng=np.random.default_rng(20261214)
def adj(x):return x.conj().T
def pt(x):return x.reshape(3,3,3,3).transpose(0,3,2,1).reshape(9,9)
eye=np.eye(9);I=np.eye(3)
P=(eye+pt(I.ravel()[:,None]*I.ravel()[None,:]))/2
def r(x):return np.einsum('ipjp->ij',x.reshape(3,3,3,3))
def proj(x):
    y=P@x@P;B=r(y)
    return y-P@np.kron((4*B-np.trace(B)*I/2)/5,I)@P
def unit(x):return x/np.linalg.norm(x)
def random():
    a=rng.standard_normal((9,9,2))@[1,1j];return unit(proj(a+adj(a)))
def fun(x,a,b,c=0):
    y=pt(x)
    return proj(a*x@x+b*pt(y@y)+c*np.kron(r(x@x),I)@x)
def sc(x,y):return np.vdot(x,y).real
def spectrum(x):
    return [np.round(np.linalg.eigvalsh(z),6) for z in [x,pt(x),r(x@x)]]
def search(a=1,b=1,c=0):
    vals={}
    for i in range(24):
        x=random()
        for j in range(500):
            g=fun(x,a,b,c)
            y=unit((g+adj(g))/2+.05*x)
            if np.linalg.norm(y-x)<1.e-10:break
            x=y
        u=sc(x,fun(x,1,0));v=sc(x,fun(x,0,1));w=sc(r(x@x),r(x@x))
        key=round(a*u+b*v+c*w,7)
        if key not in vals:vals[key]=(i,j,np.array([u,v,w]),x)
    print(a,b,c,sorted(vals,reverse=True)[:3])
    top=vals[max(vals)];print(top[:3],spectrum(top[3]))
    return top[3]
if __name__=='__main__':
    for w in [(1,1),(1,0),(0,1),(1,-1),(0,0,1)]:search(*w)

