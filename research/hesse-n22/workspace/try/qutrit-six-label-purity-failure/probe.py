from screen import *
from pathlib import Path
import gzip,struct
def frame(X,Y=1):
    w=np.exp(2j*np.pi/3)
    J=[(X,-Y*w**i,0)for i in range(3)]+[(X,0,-Y*w**i)for i in range(3)]+[(0,1,-w**i)for i in range(3)]
    V=np.array(J)
    return V/np.linalg.norm(V,axis=1,keepdims=True)
names=["X01-00874","X01-01981"]
def sample():
    with gzip.open(src.parent/"qutrit-six-label-atlas"/"directions.bin.gz","rb")as f:
        for i in range(9760):
            s,n=struct.unpack('<12sB',f.read(13))
            key=s.rstrip(b'\x00').decode('ascii')
            V=np.frombuffer(f.read(n*48),dtype='<c16').reshape(n,3)
            if key in names:yield key,V
def tests():
    yield "line",frame(1.)
    yield "thicksix",frame(10000.,10001.)
    yield from sample()
def stats(V,g):
    v,t,c,z,res=many(V[g],v=vH)
    M=np.einsum("ni,ijk->njk",c[:24].reshape(6,4),P)
    B=planes(V[g]);A=B@M@adj(B)
    print(g,v,t,res,np.round(np.linalg.eigvalsh(A)[:,1:],6).ravel())
    return c,A
if __name__=="__main__":
    for key,V in tests():
        print(key)
        for g in score(V,6)[:2]:c,A=stats(V,g)
        c,A=stats(V,np.arange(6))
        if key=="line":print(A[0])
    for t in (0.,.00005,.0001,.0005,.001,.002,.003,.004,.005,.01,.02,.03,.04,.05,.1):
        a=.5-t;V=frame(np.sqrt(a),np.sqrt(1-a))
        print(t,many(V[:6],v=vH)[0],score(V)[:1])
