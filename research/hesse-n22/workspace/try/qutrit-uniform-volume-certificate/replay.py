"""Check proof.gz with Python integers. No discovery code or third-party imports."""
import gzip,sys
from itertools import product
from pathlib import Path
from math import comb,isqrt,ceil
from collections import Counter
if not __debug__:raise RuntimeError('Assertions required')
sys.path.insert(0,str(Path(__file__).resolve().parent))
import triangle
from triangle import O,vertex
from local import check,f0,f1,reconstruct,base,tu,F
TU=ceil(O*tu)
ROOT=1<<60
indices=list(product(range(6),repeat=3))
nodes=list(product(range(2),repeat=3))
rc=[[F(comb(i,r),comb(5,r)) for r in range(6)] for i in range(6)]
def root(WW):
    result=[]
    for i,j,k in indices:
        table=[]
        for W in WW:
            tmp=[F(0)]*3
            for (p,q,r,t),coef in W.items():
                tmp[t]+=coef*rc[i][p]*rc[j][q]*rc[k][r]
            table.append(tmp)
        result.extend(ceil(max(row)*ROOT) for row in zip(*table))
    return result

def halve(v,stride):
    left=[0]*648;right=[0]*648
    for p in range(648):
        if p//stride%6:continue
        row=v[p:p+6*stride:stride]
        assert len(row)==6
        for j in range(6):
            left[p+j*stride]=row[0]<<(5-j)
            right[p+(5-j)*stride]=row[-1]<<(5-j)
            row=[c+d for c,d in zip(row,row[1:])]
    return left,right

weights=[tuple((i if a else 5-i)*(j if b else 5-j)*(k if c else 5-k)
               for a,b,c in nodes) for i,j,k in indices]

def wall(data,sign):
    # All rows must admit ONE nonnegative multiplier.
    lo,den=0,1
    for gap,offset,orient in data:
        if gap<0:
            q=offset+sign*orient
            if q>=0:return False
            if (-gap)*den>lo*(-q):lo,den=-gap,-q
    return all(gap*den >= lo*(offset+sign*orient) for gap,offset,orient in data)

def prove(net,scale,x,y,z,h,l,r,t,V):
    # D controls are scaled by 3. Other common denominators are
    # 125 O^3 scale for the objective and 125 t O^2 for the wall.
    assert 0<t<=O and not ((l+r)%2)
    assert len(V)==16
    A=V[::2];B=V[1::2]
    for (a,b,c),p,q in zip(nodes,A,B):
        v=sorted([x+a*h,y+b*h,z+c*h])
        vertex(*v,l,p)
        vertex(*v,r,q)
    s=l+r;ll=l*l;lr=l*r;rr=r*r
    d=[3*l,2*l+r,l+2*r,3*r]
    out=[]
    negative=False
    for m,(i,j,k) in enumerate(indices):
        g=9*sum(u*v for u,v in zip(weights[m],A))-125*TU
        f=9*sum(u*v for u,v in zip(weights[m],B))-125*TU
        a,b,c=net[3*m:3*m+3]
        p=a*O*O+b*O*l+c*ll
        q=a*O*O+b*O*r+c*rr
        e=2*a*O*O+b*O*s+2*c*lr
        score=(3*g*ll,f*ll+2*g*lr,g*rr+2*f*lr,3*f*rr)
        W=(3*p,p+e,q+e,3*q)
        X=5*x+i*h;Y=5*y+j*h;Z=5*z+k*h
        offset=3*(125*t*t*O+X*Y*Z)
        linear=75*(X+Y+Z-5*O)
        for u,w,D in zip(score,W,d):
            gap=u*scale-125*O*w
            negative=negative or gap<0
            out.append((gap,offset,(linear+125*D)*t*O))
    if negative:
        assert wall(out,1) or wall(out,-1), (x,y,z,h,l,r,t)
        counts['wall']+=1

counts=Counter()
def cube(data,net,scale,x,y,z,h,depth):
    if x>y or y>z:return
    assert h>0 and depth<25
    counts['cube']+=1
    counts['depth']=max(counts['depth'],depth)
    if counts['cube']%1000==0:print("progress",counts['cube'],triangle.triangles,flush=True)
    tag=next(data).strip()
    if tag==b'S':
        counts['split']+=1
        assert h%2==0
        r=h//2
        for i,U in enumerate(halve(net,108)):
            for j,V in enumerate(halve(U,18)):
                for k,W in enumerate(halve(V,3)):
                    cube(data,W,scale<<15,x+r*i,y+r*j,z+r*k,r,depth+1)
        return
    # All determinant endpoints are integers in units 1/O.
    upper=isqrt(4*(x+h)*(y+h)*(z+h)//O)+1
    a=max(0,O-x-y-z-3*h-upper)
    b=min(O-z,O-x-y-z+upper)
    if tag==b'E':
        assert a>b
        counts['empty']+=1
        return
    n=int(tag)
    assert n>0
    prev=a
    for j in range(n):
        kind,l,r,*etc=map(int,next(data).split())
        assert 0<=l<=r<=O and l<=prev
        prev=r
        counts[kind]+=1
        if kind==0:
            assert x>=O//4-f0*O and z+h<=O//4+f0*O and r<=f0*O
        elif kind==1:
            assert x>=O//4-f1*O and z+h<=O//4+f1*O
            assert l>=3*O//8-f1*O and r<=3*O//8+f1*O
        elif kind==2:
            prove(net,scale,x,y,z,h,l,r,O//8,[O//3]*16)
        else:
            assert kind==3
            prove(net,scale,x,y,z,h,l,r,etc[0],etc[1:])
    assert prev>=b

if __name__=="__main__":
    WW=list(reconstruct())
    check(WW)
    with gzip.open(base/'proof.gz','rb') as data:
        cube(data,root(WW),ROOT,0,0,0,O,0)
        assert not data.read().strip()
    print("counts",counts)
    print("vertex checks",vertex.cache_info(),"triangles",triangle.triangles)
    print("PASS exact uniform-volume inequality")
