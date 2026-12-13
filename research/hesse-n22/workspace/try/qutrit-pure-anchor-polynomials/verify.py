"""Standard-library frontend to the integer tensor check. Uses a C++20 compiler."""
from pathlib import Path
import sys,ctypes,os,subprocess,tempfile,array,functools
folder=Path(__file__).parent.resolve()
sys.path.insert(0,str(folder))
import exact as X
from univariate import curves,Z
assert __debug__
scale=1<<52
unit=1<<40
den=65536
basis=[(0,0),(0,1),(1,0),(1,1),(2,0),(3,0),(4,0),(5,0),(6,0),(8,0)]
buf=ctypes.c_void_p
def ptr(ar):
    assert ar.itemsize==8
    return buf(ar.buffer_info()[0])
def compile_into(path):
    subprocess.run([os.environ.get("CXX","c++"),"-O3","-std=c++20","-ftrapv","-Wall","-Wextra","-Werror",
                    "-shared","-fPIC",str(folder/"check.cc"),"-o",str(path)],check=True)
def terms(sign,delta=0):
    S,G=X.tensors(delta)
    table=array.array('q')
    assert len(S)==697 and len(G)==4340 and X.N==693 and X.unit==10**9
    for p,q,k,v in S+G:
        c=Z(v)*sign**q[6]/(1+(p[0]!=p[1]))
        assert -1<=k<X.N and (k<0 or max(sum(q[i:i+2])for i in range(0,8,2))<=2)
        ix=[basis.index(q[i:i+2])for i in range(0,8,2)]
        table.extend([X.pairs.index(p),k,*ix,(scale*c)//1])
    return table
def library(path,delta=0):
    lib=ctypes.CDLL(str(path))
    lib.prepare.argtypes=[ctypes.c_int,buf,ctypes.c_int]
    lib.checkBox.argtypes=[ctypes.c_int,buf,buf,buf]
    lib.vertex.argtypes=[buf]
    for i in [0,1]:
        t=terms(2*i-1,delta)
        n=lib.prepare(i,ptr(t),len(t)//7)
        assert n==108*10000+847,n
    return lib
@functools.lru_cache(None)
def axis(l,r,swap):
    assert type(l)==int and type(r)==int and 0<=l<r<=den and (swap or r<=den//2)
    a=array.array('q')
    for g in basis:
        for x,y,e in curves(Z(l,den),Z(r,den),swap,g):
            if sum(g)<=2:
                assert e==0 and min(x,y)>=0 and x+y<=1
                w,z=x*scale//1,y*scale//1
            else:w,z=0,0
            c=(x+y)*scale//1
            d=-((-e*scale)//1)+1
            a.extend([w,z,c,d])
    assert len(a)==240
    return a
def tables(box):
    a=array.array('q')
    for j in range(4):a.extend(axis(box[j],box[4+j],j>=2))
    return a
def boxcheck(lib,sign,box,Z,sample=None):
    a=tables(box)
    assert sign in [1,-1]and len(Z)==16*693
    return lib.checkBox((sign+1)//2,ptr(a),ptr(Z),ptr(sample)if sample is not None else None)
