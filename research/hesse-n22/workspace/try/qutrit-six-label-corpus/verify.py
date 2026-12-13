"""Integer proof for the literal normalized binary64 ray directions."""
from pathlib import Path
from itertools import permutations,combinations
from math import isqrt
import gzip,json,struct
from ast import literal_eval
from zipfile import ZipFile
from hashlib import sha256
from collections import Counter
assert __debug__
base=Path(__file__).resolve().parent
src=base.parent/'qutrit-interpolation-stress'/'corpus.npz'
# Strict lower bound for alpha_H. T_H=9-18 alpha_H is the root above 6.
D=10**10
A=689571953
assert (9*D-18*A)*(3*D-18*A)**2>24*D**3 and 3*D>18*A
def read(f,name,t,shape,fmt):
    with f.open(name+".npy") as h:
        assert h.read(8)==b'\x93NUMPY\x01\x00'
        meta=literal_eval(h.read(int.from_bytes(h.read(2),'little')).decode("ascii"))
        assert meta==dict(descr=t,fortran_order=False,shape=shape)
        return list(struct.iter_unpack(fmt,h.read()))
def rays(path):
    assert sha256(path.read_bytes()).hexdigest()=="430f3fe80361f1edeb79875a222dbc3060d314f856b071537017fd3584f1beaa"
    with ZipFile(path) as f:
        n=[x for (x,)in read(f,'n','<i8',(755,),'<q')]
        q=read(f,'rays','<c16',(755,10,3),'<6d')
    assert len(n)==755 and len(q)==7550 and 4<=min(n)<=max(n)<=10
    return [[integer(q[i*10+j]) for j in range(k)]for i,k in enumerate(n)]
def integer(row):
    # Clearing a common power of two does not change the ray.
    a=[t.as_integer_ratio()for t in row]
    m=max(y for x,y in a)
    assert all(m%y==0 for x,y in a)and any(x for x,y in a)
    return [(x*(m//y),z*(m//w))for (x,y),(z,w)in zip(a[::2],a[1::2])]
def diag(t):return [t]*3+[0]*6
def tr(M):return sum(M[:3])
def add(X,Y):return [x+y for x,y in zip(X,Y)]
def sub(X,Y):return [x-y for x,y in zip(X,Y)]
def pd(M):
    assert len(M)==9 and all(type(t)==int for t in M)
    x,y,z,a,b,c,u,v,w=M
    e=x*y-a*a-u*u
    det=z*e-x*(c*c+w*w)-y*(b*b+v*v)+2*((a*c-u*w)*b+(a*w+u*c)*v)
    assert min(x,e,det)>0
def collect(k,B,T):
    F=[diag(0)for i in range(k)]
    pairs=list(permutations(range(k),2)); triples=list(combinations(range(k),3))
    for ix,M in B:
        i,j=pairs[ix]
        pd(M)
        F[i]=add(F[i],M)
        F[j]=add(F[j],sub(diag(tr(M)),M))
    for ix,Ms in T:
        assert len(Ms)==3
        s=tr(Ms[0])
        assert all(tr(M)==s for M in Ms)
        assert add(add(*Ms[:2]),Ms[2])==diag(s)
        for i,M in zip(triples[ix],Ms):
            pd(M)
            F[i]=add(F[i],M)
    s=sum(map(tr,F))
    assert s>0 and s%3==0 and [sum(p)for p in zip(*F)]==diag(s//3)
    return F
def abs2(x):return x[0]**2+x[1]**2
def mul(x,y):return x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def dot(x,y):return (sum(a*b for a,b in zip(x,y)))
def upper(q,M):
    """Integer upper bounds in units 1/D on compressed norm and off-diagonal norm, divided by trace."""
    x,y,z,a,b,c,u,v,w=M
    L=[[(x,0),(a,u),(b,v)],[(a,-u),(y,0),(c,w)],[(b,-v),(c,-w),(z,0)]]
    Y=[tuple(map(sum,zip(*(mul(t,s)for t,s in zip(row,q)))))for row in L]
    h=sum(map(abs2,q))
    m=sum(dot(r,s)for r,s in zip(q,Y)); m2=sum(map(abs2,Y))
    t=tr(M)
    assert t>0 and h>0
    f2=dot(M,M)+dot(M[3:],M[3:])
    r=h*t-m; f=h*h*f2-2*h*m2+m*m
    assert 0<=2*f-r*r<=r*r and r>=0 and h*m2>=m*m
    # floor plus one is always an upper bound
    return (D*r+isqrt(D*D*(2*f-r*r)))//(2*h*t)+1,isqrt(D*D*(h*m2-m*m))//(h*t)+1
def radius(q,M):
    if not any(M):return D
    a,b=upper(q,M)
    assert a<A,(a,b,A)
    r=isqrt(b*b+D*(A-a))-b
    assert (a-A)*D+2*r*b+r*r<=0
    return r
def hesse(R):
    # Cyclic order of the nonzero coordinates. Test q2 + omega^j q1 by integer arithmetic.
    assert len(R)==9
    K=10**20
    h=isqrt(3*K*K)
    for i,x in enumerate(R):
        a,b=divmod(i,3)
        assert x[a]==(0,0)
        q=x[(a+1)%3];s=x[(a+2)%3]
        t=(2*K,0)if b==0 else(-K,(3-2*b)*h)
        E=add([2*K*j for j in s],mul(t,q))
        n=abs2(q)+abs2(s)
        # 2K * omega^b differs from t by at most 1.
        assert n>0 and (abs2(E)+abs2(q))*10**28<=4*K*K*n
def load(p):
    with gzip.open(base/p,'rt')as f:return json.load(f)
def check():
    R=rays(src);covered={}
    Btot=Ttot=0
    for ix,g,B,T in load('effects.json.gz')+load('extras.json.gz'):
        V=R[ix];k=len(g)
        assert ix not in covered and 0<=ix<len(R)
        assert 3<=k<=min(len(V),6) and sorted(set(g))==g and 0<=g[0]<=g[-1]<len(V)
        F=collect(k,B,T)
        try:
            covered[ix]=min(radius(V[j],M)for j,M in zip(g,F))
        except AssertionError:
            print("failed on",ix,g)
            raise
        Btot+=len(B);Ttot+=len(T)
    assert set(covered)==set(range(755))-{0,79}
    for ix in [0,79]:hesse(R[ix])
    print("directions by size",sorted(Counter(map(len,R)).items()))
    print("strict integer checks",len(covered),"binary",Btot,"ternary",Ttot,"Hesse tube",2)
    print("radii denominator",D)
    for k in range(4,11):
        xs=sorted((r,i)for i,r in covered.items()if len(R[i])==k)
        print(k,"min and row",xs[0],"median",xs[len(xs)//2][0])
    for r in (10**5,10**6,10**7,10**8,5*10**8,10**9):
        print("radius >=",r,"count",sum(x>=r for x in covered.values()))
    print("PASS")
if __name__=="__main__":check()
