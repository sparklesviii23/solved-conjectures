"""Lift the cost entries into an auxiliary linear space for exact interpolation."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'qutrit-pure-anchor-trace-witness'))
from forms import *
scale=10**9
margin=10000
def lifted(X):
    D=D0
    q=X[0]
    E=[([q*D]+[0]*8,[0]*9)]
    price=[q]
    planes=[]
    for i,j in [(1,19),(5,25)]:
        a,b,c,d=X[i:i+4]
        A,N,H,J,M,O=X[j:j+6]
        # A=x*a, N=sign*r*a, H=sign*cos*c, J=sin*c and analogously for d.
        price.append(a+b)
        planes.append(([D*a,D*c,D*c,D*b],[0,D*d,-D*d,0]))
        E.append(mul(([a-A,-N,H,-N,A,-J,H,-J,b],
                      [0,0,M,0,0,-O,-M,O,0]),D))
    k,l,m,n,o,p,r,s,g,f=X[9:19]
    Y=mul(([k,m,o,m,l,r,o,r,-k-l],[0,n,p,-n,0,s,-p,-s,0]),D)
    B=[(shift(z,-a0*h),v)for (z,v),h in zip(E,price)]
    def test(X,Y,u):
        return shift(sub(X[0],Y[0]),u),sub(X[1],Y[1])
    R=[test(B[i],B[j],V0*price[j])for i,j in permutations(range(3),2)]
    R.extend(test(z,Y,-D*u)for z,u in zip(B,[g,f,-g-f]))
    for i in [1,5]:yield [D*D*(X[i]*X[i+1]-X[i+2]**2-X[i+3]**2)]
    yield kron(*planes)
    yield kron(*planes,1)
    for L in planes:yield scal(L[0],D*q)
    for j,L in enumerate(R):
        yield minors(L)
        yield scal(L[0],D*q)
        if j<6:
            for i in [1,2,5,6]:yield scal(L[0],D*X[i])
        else:
            for M in planes:yield kron(L,M)
    tr=[sum(A[0][::4])for A in R[6:]]
    for i,j in combinations(range(3),2):yield [tr[i]*tr[j]]
    for i,j in permutations(range(3),2):yield scal(R[j+6][0],tr[i])

@lru_cache(None)
def map31():
    def test(i,j):
        X=[0]*31;X[i]=X[j]=1
        L=list(lifted(X))
        assert list(map(len,L))==[k*k for k in dims]
        return [v for a in L for v in a]
    A=[test(i,i)for i in range(31)]
    for i in range(31):
        for j in range(i,31):
            a=scal(A[i],2) if i==j else sub(sub(test(i,j),A[i]),A[j])
            v=tuple((k,r)for k,r in enumerate(a)if r)
            if v:yield i,j,v
@lru_cache(None)
def matrix31():
    return tuple(map31())
# A univariate function is a polynomial numerator over U^d, d from 0 to 8.
one=(1,)
U=(1,0,1)
def times(a,b):
    v=[0]*(len(a)+len(b)-1)
    for i,r in enumerate(a):
        if r:
            for j,s in enumerate(b):v[i+j]+=r*s
    return tuple(v)
def subtract(a,b):
    n=max(len(a),len(b))
    return tuple(sub(a+(0,)*(n-len(a)),b+(0,)*(n-len(b))))
def scale0(a,u):return tuple(t*u for t in a)
@lru_cache(None)
def powerU(k):
    assert k>=0
    return times(U,powerU(k-1)) if k else one
S=(0,2);C=(1,0,-1)
x2=times(S,S)
r2=times(S,C)
cap=637415
p2=subtract(scale0(x2,2000000),scale0(powerU(2),cap))
@lru_cache(None)
def cheb(j):
    if not j:return one
    if j==1:return p2
    return subtract(scale0(times(p2,cheb(j-1)),2),scale0(times(powerU(4),cheb(j-2)),cap**2))
@lru_cache(None)
def shape(a,d):
    assert len(a)<=2*d+1 and d<=8
    v=times(a,powerU(8-d))
    return v+(0,)*(17-len(v))
base=shape(one,0)
def functions(sign):
    names=[(i,0,one,0,1) for i in range(19)]
    for i,k,e in [(1,0,1),(5,1,sign)]:
        names.extend([(i,k,x2,2,1),(i,k,r2,2,e),(i+2,k,C,1,e),(i+2,k,S,1,1),
                      (i+3,k,C,1,e),(i+3,k,S,1,1)])
    return names
den=lcm(6*cap**4*10**10,D0*D0*scale,margin)
def block(i,j):
    if i>j:i,j=j,i
    return 19*i-i*(i-1)//2+j-i
assert all(block(i,j)==k for k,(i,j)in enumerate(pairs))
@lru_cache(None)
def design(sign):
    # List of terms for the upper triangle of twice the residual.
    panels=[{}for _ in pairs]
    def store(i,j,l,r,h,v=-1):
        if not h:return
        p=panels[block(i,j)]
        f=p.setdefault((l,r),{})
        f[v]=f.get(v,0)+h
    for i in range(19):store(i,i,base,base,-2*(den//margin))
    for j in range(5):
        h=shape(cheb(j),2*j)
        for t,(a,d) in enumerate([(subtract(scale0(x2,3),powerU(2)),3),(r2,1),(times(C,C),2)]):
            b=shape(a,2)
            for k,inds in enumerate([[(0,0)],[(0,1)],[(0,2)],[(1,1)],[(1,2)],[(2,2)],[(3,3),(4,4)]]):
                z=coeff[j*27+k*3+t]*(den//(d*cap**j*10**10))*(sign if t==1 else 1)
                for i0,j0 in inds:
                    y=z*(1+(i0==j0))
                    store(i0,j0,h,b,y)
                    store(i0+4*(i0>0),j0+4*(j0>0),b,h,y)
    G,J=kernel()
    for M,(a,d,c)in zip(G,[(sign,1,sign),(1,2,2),(1,1,2)]):
        for i,j in product2:
            index=[(i,j+4*(j>0),a,d)]if i<3 else [(3,7,c,1),(4,8,c,1)]
            for k in range(2):
                for l in range(2):
                    g=-M[i+4*k][j+4*l]
                    for b,f,u,v in index:
                        store(b,f,shape(cheb(k),2*k),shape(cheb(l),2*l),
                              (1+(b==f))*u*g*(den//(v*10**10*cap**(k+l))))
    for k,H in J:
        for i in range(3):
            for j in range(3):
                store(i,j+4*(j>0),base,base,-sign**k*H[i][j]*(1+(i==j==0))*(den//10**10))
    names=functions(sign)
    for i,j,r in matrix31():
        a,s,t,d,g=names[i];b,u,h,e,f=names[j]
        if s==u:l,m=shape(times(t,h),d+e),base
        else:l,m=shape(t,d),shape(h,e)
        if s==1:l,m=m,l
        y=-g*f*(den//(D0*D0*scale))*(1+(i!=j and a==b))
        for k,r0 in r:store(a,b,l,m,y*r0,k)
    return [[(l,r,tuple((k,v)for k,v in m.items()if k!=-1 and v),m.get(-1,0))for (l,r),m in p.items()] for p in panels]
def bind(sign,z):
    return [[(l,r,v+sum(h*z[k] for k,h in ks)) for l,r,ks,v in p]for p in design(sign)]
if __name__=="__main__":
    for sign in (-1,1):
        G=design(sign)
        print(sign,den,len(matrix31()),sum(map(len,G)),len(set(x[0]for p in G for x in p)))
