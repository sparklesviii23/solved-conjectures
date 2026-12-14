"""Floating regression for the simultaneous unitary and the planted marginal identities."""
import numpy as np
rng=np.random.default_rng(13901)
def mat(n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))
I=np.eye(4); v=.62;alpha=(1-v)/4;K=.842;b=.079;v3=.763;c=.14
def trace(M):return np.trace(M).real
def inn(x,M,y=None):return x.conj()@M@(x if y is None else y)
def projector(x):return np.outer(x,x.conj())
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
        d=1.32*s[0]+1.75*s[1:]
        C=[((v+alpha)*s[j]-alpha*s[0])*I-A[j]+A[0] for j in range(1,4)]
        if any(np.linalg.eigvalsh(X).min()<0 or np.linalg.eigvalsh(X).max()>v*(s[0]+s[j]) for j,X in enumerate(C,1)):continue
        seen+=1
        e=U[:,0];E=U[:,1:]
        g=np.array([X[j,0] for j,X in enumerate(C,1)])
        x=g/d;x/=np.linalg.norm(x)
        w=E@x
        B=(x.conj()@g).real
        Q=sum(x[j].conj()*inn(E[:,j],X,w) for j,X in enumerate(C)).real
        t=np.arctan2(B,Q)
        V=np.column_stack([np.cos(t)*e-np.sin(t)*w, E+np.outer((np.cos(t)-1)*w+np.sin(t)*e,x.conj())])
        defect=max(defect,np.max(np.abs(V.conj().T@V-I)))
        gain=sum(inn(U[:,j],X).real-inn(V[:,j],X).real for j,X in enumerate(A))
        lower=np.sum(abs(g)**2/(v*d))
        slack=min(slack,gain-2*(np.hypot(B,Q)-Q),2*(np.hypot(B,Q)-Q)-lower)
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
                    D=1.32*s[i]+1.75*s[j]
                    slope=(2*c*a-c*c*D)
                    correction=inn(A[j]@e,E).real
                    slack=min(slack,correction-4*p[j]*K*x*a*a,a*a/D-slope)
                    direct+=alpha*s[j]*trace(E)-trace(E@A[j])+4*p[j]*K*x*slope/v
                    total+=4*p[j]*((alpha-b)*(1-x)*s[j]+(b-K*x)*a+K*x*slope/v)
                err=max(err,abs(direct-total),np.max(abs(sumE-Q)));avg+=p[i]*total
            expect=1-v/K-(1-2*c/v)*theta-(3.07*c**2/v)*(1-4*((p*p)@s))
            err=max(err,abs(avg/K-expect))
    assert err<1.e-12 and slack>=-1.e-12
    print('frames',seen,'min slack',slack,'max identity error',err)
if __name__=='__main__':orientation();marginal()
