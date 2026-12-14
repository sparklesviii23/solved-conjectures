"""Floating regression for the simultaneous unitary and the planted marginal identities."""
import numpy as np
rng=np.random.default_rng(13901)
def mat(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
I=np.eye(4); v=.627;alpha=(1-v)/4;K=.842;b=.079;v3=.763;c=.268;kappa=1.36603
def trace(M):return np.trace(M).real
def inn(x,M,y=None):return x.conj()@M@(x if y is None else y)
def projector(x):return np.outer(x,x.conj())
def tilted(e,E,C,M,full=True):
    n=len(C)
    g=np.array([inn(E[:,j],X,e) for j,X in enumerate(C)])
    z=np.array([inn(e,X).real for X in C])
    den=(1+np.sqrt(n))*.5*M-z if full else kappa*M
    r=g/den
    U,_,Vh=np.linalg.svd((E+np.outer(e,r.conj()))*M,full_matrices=True)
    return np.column_stack([U[:,-1],U[:,:n]@Vh]),np.sum(abs(g)**2/den)
def contractions():
    slack=np.inf;defect=0;seen=0
    for d in range(2,11):
        for _ in range(500):
            M=np.exp(rng.uniform(-4,4,d-1))
            C=[]
            for m in M:
                U=np.linalg.qr(mat(d,d))[0]
                C.append((U*rng.uniform(0,m,d))@U.conj().T)
            B=np.linalg.qr(mat(d,d))[0]
            V,lower=tilted(B[:,0],B[:,1:],C,M)
            seen+=1
            gain=sum(inn(V[:,l],X).real-inn(B[:,l],X).real for l,X in enumerate(C,1))
            defect=max(defect,np.max(np.abs(V.conj().T@V-np.eye(d))))
            slack=min(slack,gain-lower)
    assert slack>=-1.e-11 and defect<1.e-11
    print('contractions in dimensions 2 through 10',seen,'min slack',slack,'orthogonality defect',defect)
def orientation():
    # The first column is the pivot. Pivots remain fixed for generating the data only.
    slack=np.inf;defect=0;seen=0
    for _ in range(5000):
        s=np.exp(rng.uniform(-.6,.6,4))
        U=I.astype(complex)
        A=[]
        for i in range(4):
            q=I-projector(U[:,0] if not i else np.linalg.qr(mat(4,4))[0][:,0])
            L=q@mat(4,6);B=.5*(q/3+(L@L.conj().T)/trace(L@L.conj().T))
            A.append(s[i]*B)
        C=[((v+alpha)*s[j]-alpha*s[0])*I-A[j]+A[0] for j in range(1,4)]
        if any(np.linalg.eigvalsh(X).min()<0 or np.linalg.eigvalsh(X).max()>v*(s[0]+s[j]) for j,X in enumerate(C,1)):continue
        seen+=1
        e=U[:,0];E=U[:,1:]
        V,lower=tilted(e,E,C,v*(s[0]+s[1:]),True)
        defect=max(defect,np.max(np.abs(V.conj().T@V-I)))
        gain=sum(inn(U[:,j],X).real-inn(V[:,j],X).real for j,X in enumerate(A))
        slack=min(slack,gain-lower)
    assert seen>=500 and slack>=-1.e-12 and defect<1.e-12
    print('unitary moves',seen,'min slack',slack,'orthogonality defect',defect)
def marginal():
    err=0;slack=np.inf;seen=0
    for n in range(4,17):
        for _ in range(15):
            H=np.linalg.qr(mat(n,4))[0].conj().T
            p=np.linalg.norm(H,axis=0)**2/4
            U=H/(2*np.sqrt(p))
            P=[projector(H) for H in U.T]
            s=rng.uniform(.4,2,n);s/=s@p
            A=[]
            for j in range(n):
                L=(I-P[j])@mat(4,5);Z=L@L.conj().T;A.append(Z*s[j]/trace(Z))
            theta=0;avg=0;seen+=1
            for i in range(n):
                e=U[:,i];Q=I-P[i];total=alpha*s[i];direct=total;sumE=np.zeros_like(Q)
                for j in range(n):
                    if i==j:continue
                    a=inn(e,A[j]).real; x=trace(P[i]@P[j]);theta+=4*p[i]*p[j]*x*a
                    E=4*p[j]*(v3*Q@P[j]@Q+b*(1-x)*Q);sumE+=E
                    D=(kappa*v+alpha)*s[i]+((kappa-1)*v-alpha)*s[j]+a
                    slope=(2*c*a-c*c*D)
                    correction=inn(A[j]@e,E).real
                    slack=min(slack,correction-4*p[j]*K*x*a*a,a*a/D-slope)
                    direct+=alpha*s[j]*trace(E)-trace(E@A[j])+4*p[j]*K*x*slope
                    total+=4*p[j]*((alpha-b)*(1-x)*s[j]+(b-K*x)*a+K*x*slope)
                err=max(err,abs(direct-total),np.max(abs(sumE-Q)));avg+=p[i]*total
            expect=1-v/K-(1-c)**2*theta-((2*kappa-1)*v*c**2)*(1-4*((p*p)@s))
            err=max(err,abs(avg/K-expect))
    assert err<1.e-12 and slack>=-1.e-12
    print('frames',seen,'min slack',slack,'max identity error',err)
if __name__=='__main__':orientation();marginal();contractions()
