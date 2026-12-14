"""One exact two-coordinate minimization on each selected numerical basis."""
from scan import *
def rotate_score(B,A):
    C=star(B)[:,None]@A@B[:,None]
    S=np.trace(A,axis1=-2,axis2=-1).real.sum(axis=-1)
    V=score(B,A)
    for i in range(3):
        x=(i+1)%3;y=(i+2)%3
        M=C[:,perm[:,1]]-C[:,perm[:,2]]
        m=.5*((M[:,:,x,x]+M[:,:,y,y]).real-np.sqrt((M[:,:,x,x]-M[:,:,y,y]).real**2+4*abs(M[:,:,x,y])**2))
        cost=m+(C[:,perm[:,0],i,i]+C[:,perm[:,2],x,x]+C[:,perm[:,2],y,y]).real
        V=np.maximum(V,1-3*cost.min(axis=1)/S)
    return V
def run(r,p,A):
    j=np.asarray(list(combinations(range(len(p)),3)))
    w=abs(np.linalg.det(r[j]))**4*np.prod(p[j],axis=1)
    a=A[j]
    S=np.trace(a,axis1=-2,axis2=-1).real.sum(axis=-1)
    Z=fourier(a)
    F,d=unitary(Z)
    B=eig(F)
    U=unitary(r[j].swapaxes(-1,-2))[0]
    vr=rotate_score(U,a);vf=rotate_score(B,a)
    test=np.stack([vr,vf,np.maximum(vr,vf)],axis=1)
    m=np.hstack([test.max(0),np.average(test,weights=w*S,axis=0)])
    return m
if __name__=='__main__':
    allm=[];names=[]
    for name,r,p,A in trials():
        m=run(r,p,A);allm.append(m);names.append(name)
        print(name,*['%.10f'%x for x in m])
    D=np.stack(allm)
    print('TOTAL',len(D))
    for j in range(6):
        i=D[:,j].argmin()
        print('column',j,names[i],'worst',D[i,j],'shortfalls',sum(D[:,j]<VH-1e-8))
