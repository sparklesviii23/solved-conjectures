"""Independent checks for the integer backend. Standard library only, no SDP software."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
import replay as r
from fractions import Fraction as F
import array,math,re,time,random
from itertools import product
from tempfile import TemporaryDirectory
from concurrent.futures import ProcessPoolExecutor
v=r.v
X=v.X
assert __debug__
def pos(A):
    # Fraction-free Bareiss elimination, exact leading minors.
    prev=1
    for i in range(len(A)):
        a=A[i][i]
        assert a>0
        for j in range(i+1,len(A)):
            for k in range(j,len(A)):
                b=A[j][k]*a-A[i][j]*A[i][k]
                A[j][k],d=divmod(b,prev)
                assert not d
        prev=a
def lower(a,b):
    # Prove a - b positive definite, with a,b in the upper triangular order.
    z=[x-y for x,y in zip(a,b,strict=True)]
    assert len(z)==190 and all(isinstance(t,F)for t in z)
    d=math.lcm(*(t.denominator for t in z))
    M=[[0]*19 for _ in range(19)]
    for (i,j),q in zip(X.pairs,z):M[i][j]=q.numerator*(d//q.denominator)
    pos(M)
def auditbox(lib,s,b,nodes,delta):
    keys=r.keys(s,b)
    Z=array.array("q")
    for k in keys:Z.extend(nodes[k])
    sample=array.array("q",[0])*(1296*190)
    assert not v.boxcheck(lib,s,b,Z,sample)
    pts=[(0,)*4,(1,)*4,(1,0,1,0),(0,1,1,0),(F(1,2),)*4,(F(1,5),F(2,7),F(7,8),F(2,3))]
    for pt in pts:
        x=[F(b[i]+t*(b[i+4]-b[i]),v.den)for i,t in enumerate(pt)]
        # Evaluate the multiplier and the rational functions directly.
        left=[math.prod(t if k else 1-t for t,k in zip(pt,ix))for ix in product(range(2),repeat=4)]
        d=math.lcm(*(t.denominator for t in left))
        weights=[int(d*t)for t in left]
        nz=[(c,nodes[k])for c,k in zip(weights,keys)if c]
        z=[F(sum(c*q[j]for c,q in nz),d)for j in range(X.N)]
        exact=X.pointval(s,(None,)*4,x,z,delta)
        assert all(isinstance(t,F)for t in exact)
        # Exact denominator weights via multiplying four linear factors, then elevating.
        one=[]
        for i,t in enumerate(pt):
            l,h=F(b[i],v.den),F(b[i+4],v.den)
            G=[1+l*l,1+l*h,1+h*h]
            W=[math.comb(2,k)*G[k]for k in range(3)]
            y=[sum(W[j]*W[k]for j in range(3)for k in range(3)if m-j-k in (0,1))*t**m*(1-t)**(5-m)
               for m in range(6)]
            assert min(y)>=0 and sum(y)==(1+x[i]**2)**2
            d=math.lcm(*(q.denominator for q in y))
            one.append([int(q*d)for q in y])
        w=[math.prod(q)for q in product(*one)]
        nz=[(190*k,c)for k,c in enumerate(w)if c]
        low=[F(sum(c*sample[u+j]for u,c in nz),sum(w)*v.unit)for j in range(190)]
        lower(exact,low)
    zero=array.array("q",[0])*(16*693)
    # A missing dual on the whole box must not validate the score by itself.
    assert v.boxcheck(lib,s,b,zero)
    return len(pts)
def independently(chunk):
    for p in chunk:
        # arbitrary precision realification, more than 80 extra binary places
        X.check([q<<96 for q in p])
    return len(chunk)
def run(d,lib,partial=False,allnodes=True,index=None):
    st=time.perf_counter()
    code=(v.folder/"check.cc").read_text()
    dims=re.search(r"int dim\[\]=\{([^}]+)\}",code)[1]
    assert tuple(map(int,dims.split(",")))==tuple(X.O.dims)
    assert tuple(X.pairs)==tuple((i,j)for i in range(19)for j in range(i,19))
    jobs,counts=r.forest(d,partial,index)
    nodes=r.readvertices(d,counts,lib)
    test=array.array("q",next(iter(nodes.values())))
    test[0]=-1
    assert lib.vertex(v.ptr(test))
    rng=random.Random(3017)
    a=0
    for sign in (-1,1):
        pool=[t for t in jobs if t[0]==sign]
        for s,b in rng.sample(pool,min(5,len(pool))):a+=auditbox(lib,s,b,nodes,0 if index is None else r.factor(index))
    print("rational PSD differences checked",a,"negative controls passed","seconds",round(time.perf_counter()-st,2),flush=True)
    if allnodes:
        vs=list(nodes.values())
        with ProcessPoolExecutor(int(r.os.environ.get("CHECK_WORKERS","4")))as pool:
            n=sum(pool.map(independently,(vs[k:k+128]for k in range(0,len(vs),128))))
        assert n==len(nodes)
        print("independent multiplier checks",63*n,"seconds",round(time.perf_counter()-st,2))
    print("PASS arithmetic audit")
if __name__=="__main__":
    with TemporaryDirectory()as tmp:
        path=Path(tmp)/"integer.so"
        v.compile_into(path)
        d=Path(sys.argv[1])if len(sys.argv)>1 and not sys.argv[1].startswith("--")else v.folder/"certificate"
        allnodes="--points"not in sys.argv
        if "--sample"in sys.argv:run(d,v.library(path),True,allnodes)
        elif "--region"in sys.argv:
            index=sys.argv[sys.argv.index("--region")+1]
            run(d,v.library(path,r.factor(index)),False,allnodes,index)
        else:
            for index in r.bands():
                print("auditing",index,flush=True)
                run(d/index,v.library(path,r.factor(index)),False,allnodes,index)
