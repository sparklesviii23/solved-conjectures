from pretest import *
def slacks(U,p,y,R):
    J=triples(len(U));UJ=U[J];D=abs(np.linalg.det(UJ))**2;pr=27*D*np.prod(p[J],axis=1)
    S=UJ.transpose(0,2,1)@UJ.conj()
    d,V=np.linalg.eigh(S)
    ds=(abs(V)**2*y[:,None]).sum(1)
    dv=np.sqrt(np.maximum(0,d))
    val=(ds*dv).sum(1)
    L=(ds*d).sum(1)
    a=2*np.sqrt(q)*val-q*L
    b=val**2/L
    return np.array([a.max(),b.max()])-R
if __name__=='__main__':
    for t in (0,np.pi/6,np.pi/3):
        for d in [.25,.5,1.,1.22,1.4,1.8,2.4]:
            y=eig(d,t)
            if min(y)<0:continue
            R=upper(y).sum()
            data=[]
            for name,U,p in frames():
                vals=[]
                for j in range(500):
                    X=U@np.linalg.qr(mat(3,3))[0] if j else U
                    vals.append(slacks(X,p,y,R))
                data.append(np.min(vals,axis=0))
            print('angle %.4f d %.2f '%(t,d),'a',np.round(np.array(data)[:,0],6),'b',np.round(np.array(data)[:,1],6),flush=True)
