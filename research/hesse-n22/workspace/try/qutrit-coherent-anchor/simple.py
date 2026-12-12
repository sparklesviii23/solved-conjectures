from weighted import *
def simple(r,a,k,d=D,L=.0105,R=.16):
    x=abs(r@r.conj().T)**2
    b=(x*x)@a
    t=x[:,k]
    B=tiltcoef(r,a,k)*d/D
    B[::4]+=a*(L*(t-1))
    B[4*k]+=2*L
    add=R*a*t*(1-t)*(b-b[k])
    B[::4]+=add
    B[4*k]+=add.sum()
    return B
def one(r,a,k,fun=simple,sweeps=20,**kw):
    B=fun(r,a,k,**kw)
    sol,C,least,bb,it=chase(r,a,k,tol=1.e-6,sweeps=sweeps,penalty=B)
    return float(sol[-1]),int(k),float(least),float(bb),it
def inspect(r,a,fun=simple,sweeps=20,**kw):
    assert norm((a[:,None]*np.stack([fun(r,a,i,**kw) for i in range(len(r))])).sum(axis=0))<1e-8
    return max(one(r,a,k,fun,sweeps,**kw) for k in range(len(r)))
def flagsets():
    for t in [0,.025,.1,.25,.5,.75,.9,.975,1.]:
        for ang in [0.,.4,1.2]:
            B=n.F.T.copy()
            y=normalize(np.cross(B[4],B[0]).conj())
            x=np.cos(ang)*B[0]+np.sin(ang)*y
            z=normalize(t*B[4]+np.sqrt(1-t*t)*x)
            r=np.vstack([B,z]);a=np.r_[np.ones(4)*.5,1.,0]
            yield 'extra%.3f-%g'%(t,ang),r,a
    for t in [0,.2,.3,.5,.8,.99]:
        for which in [0,4]:
            a=np.r_[np.ones(4)*.5,1.,0.]
            a[-1]=t*a[which];a[which]*=1-t
            r=n.F.T[[0,1,2,3,4,which]].copy()
            yield 'split-%d-%g'%(which,t),r,a
def pseudo(r,a):
    mon=np.array([np.sqrt(x)*t for x,t in zip(a,r)])
    return np.linalg.norm(mon.T@mon.conj()-I)<1.e-7
if __name__=='__main__':
    import sys
    from itertools import chain
    for name,r,a in chain(flagsets(),testsets(n=80)):
        assert pseudo(r,a)
        Y=inspect(r,a,R=float(sys.argv[1]) if len(sys.argv)>1 else .16)
        print(name,*([round(x,8) for x in Y]),round(a[Y[1]],4),flush=True)
