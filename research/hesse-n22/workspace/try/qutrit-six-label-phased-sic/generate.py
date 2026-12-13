from discover import *
import intervals as V
from fractions import Fraction as F
import time,sys
def pack(M):
    q=np.round(np.diag(M).real*scale).astype(np.int64).tolist()
    for i,j in combinations(range(3),2):
        q.extend([int(round(scale*M[i,j].real)),int(round(scale*M[i,j].imag/np.sqrt(3)))])
    return np.array(q,dtype=np.int64)
def decode(q):
    M=np.diag(q[:3].astype(complex))
    for k,(i,j)in enumerate(combinations(range(3),2)):
        M[i,j]=q[3+2*k]+1j*np.sqrt(3)*q[4+2*k];M[j,i]=M[i,j].conj()
    return M/scale
def adjust(Z):
    # Clear all projection denominators with a factor nine.
    Q=np.array([pack(M)for M in Z])
    tr=Q[:,:3].sum(axis=1)
    Q=3*Q
    Q[:,:3]-=tr[:,None]
    Q=3*Q-Q.sum(axis=0)
    Q[:,:3]+=tr.sum()
    amin=np.linalg.eigvalsh([decode(q)for q in Q]).min()
    Q[:,:3]+=max(30,int(np.ceil(40.-scale*amin)))
    return Q.tolist()
def at(p):
    t=float(p)
    angle=2*np.arctan(np.sqrt(3)*t)
    W=rays(angle)[list(S)]
    v0=vH+.125*t-.20*t*t
    groups=[tuple(S.index(j)for j in g)for g in V.J]
    val,stat,c,z,res=many(W,groups,v=v0)
    Z=np.array([herm(y)for y in z[25:].reshape(-1,21)])
    D=Z[30:].reshape(17,3,3,3)
    data=[adjust(q)for q in D]
    M=V.node(data)
    valid=all(V.psd(V.gap(M[i],p,i))for i in S)
    print("node",round(t,9),val,stat,res,valid,flush=True)
    return data,M,valid
def fit(name):
    t0=time.perf_counter()
    d={F(0):(None,V.original(),True)}
    L=[]
    def get(x):
        if x not in d:
            data,M,valid=at(x)
            assert valid,x
            d[x]=(data,M,valid)
        return d[x][1]
    def walk(a,b,depth=0):
        v=get(a);w=get(b)
        if V.edge(a,b,v,w):
            L.append(b)
            print("ok",a,b,depth,"count",len(L),"seconds",time.perf_counter()-t0,flush=True)
            return
        assert depth<18,(a,b)
        m=(a+b)/2
        walk(a,m,depth+1);walk(m,b,depth+1)
    walk(F(0),V.stop)
    Path(name).write_text(json.dumps([[t.numerator,t.denominator,d[t][0]]for t in L],separators=(',',':'))+'\n')
if __name__=="__main__":fit(sys.argv[1])
