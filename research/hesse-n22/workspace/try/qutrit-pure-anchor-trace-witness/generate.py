import json
import envelope as E
from point import *
from fractions import Fraction as F
def encode(U):
    z=[]
    for x in U:
        if np.isscalar(x):z.append(max(1,round(float(x)*E.SCALE)));continue
        n=len(x)
        assert np.max(abs(x.imag))<=1.e-6*max(1.,np.max(abs(x)))
        M=x.real
        assert np.max(abs(M))<9.e9
        Z=np.round(E.SCALE*.5*(M+M.T)).astype(np.int64)
        Z+=np.eye(n,dtype=np.int64)*50
        z.extend(Z.ravel().tolist())
    E.check_z(z)
    return z
def row(t):
    x=(2*t/(1+t*t))**2
    return [x,x,-1.,0.]
def vertex(t):
    r=row(float(t))
    for p in [.00015,.0005,.00002,.0015,.003,.006,.01,.03,.05,.1,.000001]:
        d,U,(M,q,G,opt)=point(r,penalty=p)
        W=sum(np.trace(a).real if isinstance(a,np.ndarray)else a for a in U)
        if d<.00025:continue
        if W>2.e3:
            # Reduce the magnitude of an infeasibility witness.
            for cap in [500,2000,5000,20000,100000,500000]:
                Z=[a*min(1.,cap/W) for a in U]
                if np.linalg.eigvalsh(residual(q,G,Z)).min()>.0004:
                    U=Z
                    break
            else:continue
        z=encode(U)
        R=E.power(z);A=np.zeros((19,19))
        for (i,j),b in zip(E.pairs,zip(*R[0])):
            A[i,j]=A[j,i]=sum(a/R[1]*float(t)**k for k,a in enumerate(b))/(2*(1+float(t)**2)**10)
        C=residual(q,G,U)-np.eye(19)/E.margin
        err=np.max(abs(C-A))
        assert err<1.e-5,(t,err,np.unravel_index(abs(A-C).argmax(),A.shape))
        if np.linalg.eigvalsh(A).min()>.00001:return z,R
    raise ValueError(t)
def fit(name):
    d={};t0=time.perf_counter()
    def get(x):
        if x not in d:d[x]=vertex(x)
        return d[x][1]
    def walk(a,b,depth=0):
        R=get(a);U=get(b)
        if E.check_edge(a,b,R,U):
            print("ok",a,b,"depth",depth,"vertices",len(d),"time",time.perf_counter()-t0,flush=True)
            return
        assert depth<22
        c=(a+b)/2
        walk(a,c,depth+1);walk(c,b,depth+1)
    walk(F(0),F(1,2))
    E.Path(name).write_text(json.dumps([[x.numerator,x.denominator,d[x][0]] for x in sorted(d)],separators=(',',':'))+'\n')
if __name__=="__main__":fit(sys.argv[1])
