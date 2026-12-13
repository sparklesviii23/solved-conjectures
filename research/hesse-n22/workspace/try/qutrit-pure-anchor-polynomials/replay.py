"""Replay a four-parameter cover; the complete root list is mandatory unless --sample is requested."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent.resolve()))
import verify as v
from itertools import product
from domains import grid,bands,factor
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import struct,gzip,lzma,array,json,os,time
assert __debug__
def boxes():
    h=v.den//16
    for s,i,j,k,l in product((-1,1),range(8),range(8),range(8),range(8)):
        if i<=j:yield s,(i*h,j*h,2*k*h,2*l*h,(i+1)*h,(j+1)*h,(2*k+2)*h,(2*l+2)*h)
def leaves(b,t):
    if t==0:
        yield b
        return
    assert type(t)==list and type(t[0])==int and 0<=t[0]<4
    i=t[0];m=(b[i]+b[4+i])//2
    assert b[i]<m<b[4+i]
    count=1
    for j in (4+i,i):
        q=list(b);q[j]=m
        if q[0]<q[5]:
            yield from leaves(tuple(q),t[count])
            count+=1
    assert count==len(t)
def keys(s,b):return [((s+1)//2,)+x for x in product(*zip(b[:4],b[4:]))]
def forest(d,partial=False,index=None):
    with gzip.open(d/"tree.json.gz","rt")as h:trees,counts=json.load(h)
    roots=list(boxes() if index is None else grid(index))
    assert len(roots)==(4608 if index is None else 4480 if index=="outer"else 128)
    chosen=[i for i,t in trees]
    assert chosen==sorted(set(chosen)) and all(type(i)==int and 0<=i<len(roots)for i in chosen)
    if not partial:assert chosen==list(range(len(roots)))
    else:print("PARTIAL replay",len(chosen),"of",len(roots),"roots",flush=True)
    jobs=[]
    for i,tree in trees:
        s,b=roots[i]
        jobs.extend((s,box)for box in leaves(b,tree))
    assert jobs
    return jobs,counts
def readvertices(d,counts,lib):
    m=20+693*8
    nodes={}
    for i,n in enumerate(counts):
        assert type(n)==int and n>0
        with lzma.open(d/("vertices%03d.xz"%i),"rb")as f:
            part=f.read()
        assert len(part)==m*n
        for j in range(0,len(part),m):
            k=struct.unpack_from("<5i",part,j)
            assert k not in nodes
            z=array.array("q",part[j+20:j+m])
            if sys.byteorder!="little":z.byteswap()
            assert len(z)==v.X.N and max(z)<=10**15 and min(z)>=-10**15
            a=lib.vertex(v.ptr(z))
            assert not a,("PSD multiplier",k,a)
            nodes[k]=z
    return nodes
def run(d,lib,partial=False,index=None):
    t0=time.perf_counter()
    jobs,counts=forest(d,partial,index)
    nodes=readvertices(d,counts,lib)
    expected={k for s,b in jobs for k in keys(s,b)}
    assert expected==set(nodes)
    print("vertices",len(nodes),"positive multipliers",len(nodes)*63,"leaves",len(jobs),flush=True)
    for s,b in jobs:
        for i in range(4):v.axis(b[i],b[i+4],i>=2)
    print("intervals",v.axis.cache_info().currsize,"seconds",round(time.perf_counter()-t0,2),flush=True)
    def test(sb):
        s,b=sb
        Z=array.array("q")
        for k in keys(s,b):Z.extend(nodes[k])
        a=v.boxcheck(lib,s,b,Z)
        assert not a,(s,b,a)
        return a
    with ThreadPoolExecutor(max_workers=int(os.environ.get("CHECK_WORKERS","6")))as pool:
        for i,a in enumerate(pool.map(test,jobs),1):
            if i%2000==0:print("checked",i,"seconds",round(time.perf_counter()-t0,2),flush=True)
    print("controls",1296*len(jobs),"dimension 19","seconds",round(time.perf_counter()-t0,2))
    print("PASS sample" if partial else ("PASS region "+str(index)),flush=True)
    return len(nodes),len(jobs)
if __name__=="__main__":
    with TemporaryDirectory()as tmp:
        path=Path(tmp)/"integer.so"
        v.compile_into(path)
        d=Path(sys.argv[1])if len(sys.argv)>1 and not sys.argv[1].startswith("--")else v.folder/"certificate"
        if "--sample"in sys.argv:
            run(d,v.library(path),True)
        elif "--region"in sys.argv:
            index=sys.argv[sys.argv.index("--region")+1]
            assert index in bands()
            run(d,v.library(path,factor(index)),False,index)
        else:
            a=b=0
            for index in bands():
                print("region",index,"coefficient",factor(index),flush=True)
                u,z=run(d/index,v.library(path,factor(index)),False,index)
                a+=u;b+=z
            print("total vertices",a,"multipliers",a*63,"leaves",b,"controls",b*1296)
            print("PASS complete four-parameter inequality with localized Gram correction.")
