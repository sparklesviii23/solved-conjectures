"""Nonconvex search for a Parseval frame failing simultaneous amplitude rounding."""
from scan import *
from scipy.optimize import minimize
import sys
def real(Y):return np.ascontiguousarray(Y).view(float).ravel()
def rows(u):return u[:-1].view(complex).reshape(-1,3)
def frame(u):
    Y=rows(u)
    K=Y.conj().T@Y-np.eye(3)
    return np.r_[K.diagonal().real,real(K[np.triu_indices(3,1)])]
def fjac(u):
    Y=rows(u)
    r=np.eye(9);T=np.zeros((9,3,3),complex)
    T[:,np.arange(3),np.arange(3)]=2*r[:,:3]
    i,j=np.triu_indices(3,1)
    T[:,i,j]=r[:,3:].copy().view(complex)
    T[:,j,i]=T[:,i,j].conj()
    return np.column_stack(((Y@T).copy().view(float).reshape(9,-1),np.zeros(9)))
class Constraints:
    def __init__(self,N=36,v=q):self.grid=grid(N,v);self.u=None
    def update(self,u):
        if self.u is not None and np.array_equal(u,self.u):return
        self.u=u.copy()
        Y=rows(u);K=comb(len(Y));d=np.linalg.norm(Y,axis=1)
        V=Y/np.maximum(d,1e-10)[:,None];X=V[K]
        A=X.conj()@X.transpose(0,2,1);a=np.arange(3);b=(a+1)%3;c=(a+2)%3
        dot=A[:,b,c];over=abs(dot)**2;idx=np.argsort(over,axis=1)
        cross=np.cross(X[:,b],X[:,c]);det=np.einsum('ij,ij->i',cross[:,0],X[:,0])
        M=np.column_stack((np.ones(len(X)),abs(det),np.take_along_axis(over,idx,axis=1)))
        F=M@self.grid;j=F.argmax(axis=1)
        self.z=F[np.arange(len(F)),j]-u[-1]
        l=self.grid[1,j]
        w=np.take_along_axis(self.grid[2:,j].T,np.argsort(idx,axis=1),axis=1)
        G=(l*det/np.maximum(1e-10,abs(det)))[:,None,None]*cross.conj()
        G+=2*((w[:,c]*dot[:,c].conj())[:,:,None]*X[:,b]+(w[:,b]*dot[:,b])[:,:,None]*X[:,c])
        G=(G-X*np.einsum('ijk,ijk->ij',X.conj(),G).real[:,:,None])/np.maximum(d[K],1e-10)[:,:,None]
        J=np.zeros((len(K),*V.shape),complex);J[np.arange(len(K))[:,None],K]=G
        self.g=np.column_stack((J.view(float).reshape(len(K),-1),-np.ones(len(K))))
    def f(self,u):self.update(u);return self.z
    def jac(self,u):self.update(u);return self.g
def attack(Y,N=36,v=q):
    A=Constraints(N,v)
    u=np.r_[real(Y),score(Y,N,v)];g=np.zeros_like(u);g[-1]=-1
    r=minimize(lambda x:-x[-1],u,method='SLSQP',jac=lambda x:g,constraints=[
        dict(type='eq',fun=frame,jac=fjac),dict(type='ineq',fun=A.f,jac=A.jac)],options=dict(ftol=5e-12,maxiter=300))
    Q=np.linalg.qr(rows(r.x))[0]
    return Q,score(Q,90,v),r.nit,r.success
def samples(n,t,seed):
    rng=np.random.default_rng(seed)
    for i in range(t):
        R=rng.normal(size=(n,3))+1j*rng.normal(size=(n,3))
        if i%7==6:R=R.real+0j
        if n==9 and i%3==2:R=hesse_rows()+.15*R
        yield np.linalg.qr(R)[0]
if __name__=='__main__':
    A=Constraints();Y=next(samples(7,1,123));u=np.r_[real(Y),0]
    du=np.random.default_rng(42).standard_normal(len(u))*1e-7
    for f,J in [(frame,fjac),(A.f,A.jac)]:
        e=np.linalg.norm((f(u+du)-f(u-du))/2-J(u)@du)/np.linalg.norm(du)
        print('jac err',e,flush=True)
        assert e<1e-7
    for n in range(4,10):
        best=-1
        for i,Y in enumerate(samples(n,int(sys.argv[1]),100+n)):
            X,z,m,b=attack(Y)
            if z>best+1e-11:
                best=z
                print(n,i,'res',z,'upper',upper(X,90),m,b,flush=True)
                np.save('best%d'%n,X)
