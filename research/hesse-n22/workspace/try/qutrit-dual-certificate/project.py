"""Build a nearby exactly normalized functional. The later PSD checker uses integers."""
from rr import *
from scipy.sparse.linalg import splu
def form(sol,n):
    i=[];j=[];v=[]
    for a,(p,d) in enumerate(sol):
        h=math.sqrt(sum(x*x for x in d.values()))
        for k,r in d.items():
            i.append(a);j.append(k);v.append(r/h)
    return sparse.csr_matrix((v,(i,j)),shape=(len(sol),n+1))
def snap(sol,w,den=2**56):
    n=len(w)
    r=[F(round(t*den),den) for t in w]+[F(-1)]
    for p,d in reversed(sol):
        r[p]=-sum(r[j]*x for j,x in d.items() if j!=p)/F(d[p])
    L=math.lcm(*(t.denominator for t in r))
    return L,[int(t.numerator*(L//t.denominator)) for t in r[:-1]]
def dump(path,L,y):
    with open(path,'wb') as f:f.write(gzip.compress(json.dumps([L,y],separators=(',',':')).encode(),mtime=0))
def read(path):
    return json.load(gzip.open(path))
def numeric(tag,Y,detail=False):
    from facial import rounded
    worst=1;stats=[]
    for j,D,S in sections(tag):
        T=matrix(tag,j)
        N=rounded(tag,j)
        lo=1;neg=[]
        for i,k,n,d,M,a in matblocks(T@Y[S],D):
            if i in N:
                u=la.null_space(N[i])
                if not u.shape[1]:continue
                M=u.T@M@u
            w=np.linalg.eigvalsh(M)[0]
            if w<=0:neg.append((float(w),i,k))
            if w<lo:lo=w
        print(tag,j,"min",lo,"negative",len(neg), sorted(neg)[:(6 if detail else 2)],flush=True)
        if neg:stats.extend([(j,i,r) for r,i,k in neg])
        worst=min(worst,lo)
    return worst,stats
def near(tag):
    y=weights(tag)
    s=load(tag)
    A=form(s,len(y))
    C=A[:,:-1];b=A[:,-1].toarray().ravel()
    R=splu((C@C.T).tocsc())
    v=y.copy()
    for _ in range(6):v-=C.T@R.solve(C@v-b)
    print("projected res",np.max(abs(C@v-b)),np.max(abs(v-y)))
    L,W=snap(s,v)
    u=np.array([k/L for k in W])
    print("den",L.bit_length(),"bits","snap",np.max(abs(u-v)),"change",np.max(abs(u-y)),flush=True)
    dump(tag+'-candidate.gz',L,W)
    numeric(tag,u,True)
if __name__=="__main__":near(sys.argv[1])
