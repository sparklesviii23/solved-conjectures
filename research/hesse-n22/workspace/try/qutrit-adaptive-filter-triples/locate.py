"""Enclose the ambient data reconstructed from the archived binary64 numbers."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import cert as C
from math import isqrt
from zipfile import ZipFile
from ast import literal_eval
import struct
assert __debug__
L=10**30
class T:
    def __init__(self,a,b):self.a=a;self.b=b
    def __add__(self,q):return T(self.a+q.a,self.b+q.b)
    def __neg__(self):return T(-self.b,-self.a)
    def __sub__(self,q):return self+(-q)
    def __mul__(self,q):
        s=[x*y for x in (self.a,self.b)for y in (q.a,q.b)]
        return T(min(s)//L,-(-max(s)//L))
    def sq(self):
        # The archived geometry uses the positive part before taking a root.
        return T(isqrt(L*max(0,self.a)),1+isqrt(L*max(0,self.b)))
    def inv(self):
        assert self.a>0
        return T((L*L)//self.b,-((-L*L)//self.a))
Z=T(0,0);I=T(L,L)
def interval(x):
    a,b=x.as_integer_ratio()
    return T((a*L)//b,-((-a*L)//b))
def load(f,name):
    with f.open(name+".npy") as h:
        assert h.read(8)==b'\x93NUMPY\x01\x00'
        meta=literal_eval(h.read(int.from_bytes(h.read(2),'little')).decode("ascii"))
        assert meta["descr"]=="<f8" and not meta["fortran_order"]
        a,b=meta["shape"]
        s=h.read()
        assert len(s)==8*a*b
        return list(struct.iter_unpack("<"+"d"*b,s))
def real(z):return z,Z
def add(x,y):return x[0]+y[0],x[1]+y[1]
def neg(x):return -x[0],-x[1]
def adj(x):return x[0],-x[1]
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def ambient(row,c):
    x,y,a,b,h,w,u,v=map(interval,row)
    V=[[real(I),real(Z),real(Z)],[real(x.sq()),real((I-x).sq()),real(Z)],
       [real(y.sq()),mul(real((I-y).sq()),(a,b)),real(((I-y)*(I-a*a-b*b)).sq())]]
    def dot(X,Y,i,j):return mul(X[i],adj(Y[j]))
    def cost(X,k):
        p,q,r,s=map(interval,c[4*k:4*k+4]);D=[[real(p),(r,s)],[(r,-s),real(q)]]
        J=real((I+X[0][0]).inv())
        Q=[[neg(adj(X[1])),neg(adj(X[2]))]]
        for i in [1,2]:
            Q.append([add(real(I if i==j else Z),neg(mul(J,dot(X,X,i,j))))for j in [1,2]])
        M=[[real(Z)for _ in range(3)] for i in range(3)]
        for i in range(3):
            for j in range(3):
                for l in range(2):
                    for m in range(2):
                        M[i][j]=add(M[i][j],mul(mul(Q[i][l],D[l][m]),adj(Q[j][m])))
        return M
    R=[[real(I if i==j else Z)for j in range(3)]for i in range(3)]
    for p,X in zip([w,u,v],V):
        for i in range(3):
            for j in range(3):R[i][j]=add(R[i][j],neg(mul(real(p),dot(X,X,i,j))))
    return [cost(X,k)for k,X in enumerate(V)]+[R]
def run():
    data=C.json.loads(Path("cuts.json").read_text())
    with ZipFile("rows.npz") as f:rows=load(f,'rows');cost=load(f,'cost')
    assert [t['row']for t in data]==list(range(16))
    err=0
    for d in data:
        i=d['row']
        for M,W in zip(ambient(rows[i],cost[i]),d["A"]+[d["R"]]):
            assert len(W)==18
            Y=[M[u][v][k]for k in range(2)for u in range(3)for v in range(3)]
            D=[max(abs(y.a*C.unit-q*L),abs(y.b*C.unit-q*L))for y,q in zip(Y,W)]
            # Maximum absolute row and column sums of the 6 by 6 realification.
            err=max(err,max(sum(D[o+3*u+v]for v in range(3)for o in (0,9))for u in range(3)))
            err=max(err,max(sum(D[o+3*u+v]for u in range(3)for o in (0,9))for v in range(3)))
    assert C.Q(err,L*C.unit)<C.delta
    print("checked rows",len(data),"operator norm error at most",C.Q(err,L*C.unit))
    print("PASS")
if __name__=="__main__":run()
