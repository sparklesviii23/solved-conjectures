"""Standard-library-only alternative replay. No native compiler or floating-point decisions.

All products of the four rounded univariate controls are formed exactly in
Python integers. Only the initial tabulation and the final Schur tests round.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
import exact as X
from univariate import curves
from domains import factor,bands
from replay import forest,keys
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import lzma,struct,os,array,time,math,random
assert __debug__
P=190
B=6**4
bits=62
K=1<<bits
den=65536
def read(d,counts):
    for i,n in enumerate(counts):
        assert type(n)==int and n>0
        with lzma.open(d/("vertices%03d.xz"%i),"rb") as f:raw=f.read()
        sz=20+8*X.N
        assert len(raw)==sz*n
        for j in range(0,len(raw),sz):
            k=struct.unpack_from("<5i",raw,j)
            z=array.array("q",raw[j+20:j+sz])
            if sys.byteorder!="little":z.byteswap()
            yield k,z
@lru_cache(None)
def axis(a,b,swap,g):
    assert type(a)==type(b)==int and 0<=a<b<=den
    assert swap or b<=den//2
    T=curves(F(a,den),F(b,den),swap,g)
    if sum(g)<=2:
        assert all(w==0 and min(u,v)>=0 and u+v<=1 for u,v,w in T)
    def row(u,v,w):
        m=(K*(u+v))//1
        e=1-(-K*w//1)
        return u*K//1,v*K//1,m,abs(m)+e
    return tuple(map(lambda x:row(*x),T))
@lru_cache(None)
def sparse(s,index):
    S,G=X.tensors(factor(index))
    assert len(S)==697 and len(G)==4340 and X.N==693
    T=defaultdict(list);U=defaultdict(list)
    assert tuple(X.pairs)==tuple((i,j)for i in range(19)for j in range(i,19))
    d=2*X.unit*math.lcm(*(F(c).denominator for _,_,_,c in G))
    for p,q,k,c in S+G:
        c=F(c)*s**q[6]/(1+(p[0]!=p[1]))
        j=X.pairs.index(p)
        w=tuple(q[i:i+2]for i in range(0,8,2))
        if k<0:T[w].append((j,(K*c)//1))
        else:
            assert max(map(sum,w))<=2
            y=c*d/X.unit
            assert y.denominator==1
            U[j,w].append((k,y.numerator))
    assert len(T)==108 and len(U)==847
    return T,U,d
def tensor(V,j):
    # Shape [6,6,6,6], in row-major order.
    z=[1]
    for h in V:z=[a*t[j]for a in z for t in h]
    return z
def interpolate(z,T):
    # First axis is slowest in both the 2^4 input array and the 6^4 output.
    for h in T:
        m=len(z)//2
        z=[a*t[0]+b*t[1] for a,b in zip(z[:m],z[m:]) for t in h]
    return z
def verify(s,b,nodes,index):
    S,G,d=sparse(s,index)
    def tab(w):return [axis(b[i],b[i+4],i>=2,g)for i,g in enumerate(w)]
    mat=[[0]*B for _ in range(P)]
    err=[0]*P
    for (p,w),L in G.items():
        z=[sum(u[j]*c for j,c in L)*K//d for u in nodes]
        # One floor on the initial coefficient. Each exact affine contraction
        # has norm <=1. Each rounded map also has norm <=1 and differs by
        # at most 2/K in row norm.
        err[p]+=1+((8*max(map(abs,z))+K-1)//K)
        z=interpolate(z,tab(w))
        mat[p]=[a-t for a,t in zip(mat[p],z)]
    errors=[[0]*B for j in range(19)]
    for p,(i,j)in enumerate(X.pairs):
        q=err[p]<<(4*bits)
        errors[i]=[a+q for a in errors[i]]
        if i!=j:errors[j]=[a+q for a in errors[j]]
    for w,L in S.items():
        a=tab(w)
        m=tensor(a,2);v=tensor(a,3)
        e=[t-abs(u)for u,t in zip(m,v)]
        for p,c in L:
            mat[p]=[u+c*h for u,h in zip(mat[p],m)]
            r=abs(c);i,j=X.pairs[p]
            E=[r*t+u for t,u in zip(e,v)]
            errors[i]=[a+t for a,t in zip(errors[i],E)]
            if i!=j:errors[j]=[a+t for a,t in zip(errors[j],E)]
    # Scale K^5. Floor after conversion to K and subtract the matrix size.
    start=0
    for i in range(19):
        mat[start]=[u-t for u,t in zip(mat[start],errors[i])]
        start+=19-i
    for k,H in enumerate(zip(*mat)):
        A=[];p=0
        for i in range(19):
            q=p+19-i
            row=[0]*i+[u>>(4*bits)for u in H[p:q]]
            row[i]-=19;A.append(row)
            p=q
        assert X.E.positive(A),(s,b,k)
def test(job):
    index,s,b,nodes=job
    verify(s,b,nodes,index)
    return 1
def vertex(z):
    X.check([a<<96 for a in z])
    return 1
def run(d,index,workers,limit):
    t0=time.perf_counter()
    jobs,counts=forest(d,False,index)
    nodes=dict(read(d,counts))
    assert len(nodes)==sum(counts) and set(nodes)=={k for s,b in jobs for k in keys(s,b)}
    if limit:
        jobs=random.Random(984).sample(jobs,min(limit,len(jobs)))
    inputs=((index,s,b,[nodes[k] for k in keys(s,b)])for s,b in jobs)
    with ProcessPoolExecutor(workers)as pool:
        if limit:
            for k in {k for s,b in jobs for k in keys(s,b)}:vertex(nodes[k])
        else:assert sum(pool.map(vertex,nodes.values(),chunksize=96))==len(nodes)
        print(index,len(nodes),"vertices",len(jobs),"boxes",round(time.perf_counter()-t0,2),"seconds",flush=True)
        for i,_ in enumerate(pool.map(test,inputs,chunksize=1),1):
            if i%100==0 or i==len(jobs):print(index,i,"seconds",round(time.perf_counter()-t0,2),flush=True)
        assert i==len(jobs)
    print("PASS",index,"sample"if limit else "complete",B*len(jobs),"Bernstein controls",flush=True)
if __name__=="__main__":
    d=Path(__file__).resolve().parent/"certificate"
    workers=int(os.environ.get("CHECK_WORKERS","6"))
    limit=int(sys.argv[2])if len(sys.argv)>2 else 0
    for name in (sys.argv[1:2]or bands()):
        run(d/name,name,workers,limit)
