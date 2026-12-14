from cube import *
from fractions import Fraction as Q
def gu():
    out=[]
    for j in range(3):
        for k in range(j):
            z=np.outer(I[j],I[k])
            out.extend([(z+adj(z))/np.sqrt(2),1j*(z-adj(z))/np.sqrt(2)])
    out.extend([np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)])
    return np.array(out)
vs=np.array([random() for _ in range(45)]).reshape(45,81)
v=np.linalg.qr(np.concatenate([vs.real,vs.imag],axis=1).T)[0][:,:27].T
V=(v[:,:81]+1j*v[:,81:]).reshape(27,9,9)
def rep(g):
    G=np.kron(g,I)+np.kron(I,g)
    d=-1j*(G@V-V@G)
    return (V.conj().reshape(27,-1)@d.reshape(27,-1).T).real
U=np.array([rep(g) for g in gu()])
def cas(a):
    return sum(u@a@u.T for u in U)
def swap(x,y):
    i,j=np.triu_indices(27)
    return (x[i]*y[j]+x[j]*y[i])*np.where(i==j,.5,.5**.5)
def flat(x):
    i,j=np.triu_indices(27)
    return x[i,j]*np.where(i==j,1,2**.5)
def full(x):
    i,j=np.triu_indices(27)
    y=np.zeros((27,27))
    y[i,j]=x*np.where(i==j,1,2**-.5)
    y[j,i]=y[i,j]
    return y
C=np.stack([flat(cas(full(x))) for x in np.eye(378)])
w,Q0=np.linalg.eigh(C)
w=np.rint(w).astype(int)
ww=dict(zip(*np.unique(w,return_counts=True)))
def foo(x):
    u=(V.conj().reshape(27,-1)@x.ravel()).real
    v=swap(u,u)@Q0
    a,b=fun(x,1,0),fun(x,0,1)
    return np.array([sc(a,a),sc(b,b),sc(a,b),sc(r(x@x),r(x@x)),1]+[v[w==j]@v[w==j] for j in ww])
O=I.ravel()
M=unit(proj(np.outer(O,O)))
N=unit(proj(np.kron(np.diag([1,0,0]),np.diag([1,0,0]))))
L=unit(proj(np.diag([1,0,0,0,1,0,0,0,1.])))
if __name__=='__main__':
    print(ww)
    X=np.stack([foo(x) for x in [M,N,L]+[random() for _ in range(90)]])
    print(np.linalg.svd(X,compute_uv=False))
    for x in X[:3]:print(' '.join(str(Q(float(t)).limit_denominator(10000)) for t in x))
    from scipy.optimize import linprog
    for sel in [[3,4,5,6,7,8,9,10,11],[3,4,5,6,7,8,9,10,11,12]]:
        if max(sel)>=X.shape[1]:continue
        y=X[:,0]+X[:,1]+2*X[:,2]
        s=linprog(np.eye(len(sel))[1],A_eq=X[:,sel],b_eq=y,bounds=[(None,0),(None,None)]+[(None,0)]*(len(sel)-2))
        if s.success:print(s.fun,s.x)
    for indices in [[4,3,0,1,2],[4,3,0,1],[4,3,0,2]]:
        z=np.linalg.lstsq(X[:,indices],X,rcond=None)
        print(indices,z[1].round(6))
        if np.max(abs(X[:,indices]@z[0]-X))<1e-8:
            for a in z[0].T:print(' '.join(str(Q(float(t)).limit_denominator(10000)) for t in a))
            break
