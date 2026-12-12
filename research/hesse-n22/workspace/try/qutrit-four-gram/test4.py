"""Numerical cross-check of the algebra using direct complex matrix arithmetic."""
import numpy as np,four,collapse,sys
from itertools import product
from math import prod
rng=np.random.default_rng(202612)
def fill(dims):return rng.normal(size=dims)+1j*rng.normal(size=dims)
def setup():
    m=np.linalg.qr(fill((9,3)))[0]
    u=3*np.sum(abs(m)**2,axis=1)
    v=m/np.sqrt(u[:,None]/3)
    proj=np.einsum('ij,ik->ijk',v,v.conj())
    h=(np.eye(3)-proj)@fill((9,3,3))
    cost=h@h.conj().transpose(0,2,1)
    cost/=u@np.trace(cost,axis1=-2,axis2=-1).real/9
    return u,v,cost
def op(m,V):
    a,b,x=m;G=V.conj()@V.T
    z=prod(G[i//4,i%4] for i in x)
    return z*(np.eye(3) if a<0 else np.outer(V[a],V[b].conj()))
def row(kind,g,V):
    a,x=g;G=V.conj()@V.T
    z=prod(G[i//4,i%4] for i in x)
    if kind=='col':return V[a[0]]*z
    if kind=='nor':return np.cross(V[a[0]],V[a[1]]).conj()*z
    return np.eye(3)*z
def equal(d,V):
    err=0.;n=0
    for s,l in four.rels(2*d+1):
        err=max(err,np.max(abs(sum(x*op(m,V) for x,m in l))));n+=1
    print('zero identities',n,err)
    for k in ['col','nor','sca']:
        err=0.;n=0
        for g in four.generator(k,d):
            for _ in range(10):
                a=g[rng.integers(len(g))];b=g[rng.integers(len(g))]
                x=row(k,a,V);y=row(k,b,V)
                target=x@y.conj() if x.ndim==2 else np.outer(x,y.conj())
                err=max(err,np.max(abs(target-sum(s*op(m,V) for s,m in four.pair(k,a,b)))));n+=1
        print('generator',k,n,err)
        assert err<1e-10
def eval3(H,V,A):
    G=V.conj()@V.T
    ed=[(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]
    def f(p):return sum(float(z)*prod(G[i,j]**((q>>(4*l))&15) for l,(i,j) in enumerate(ed)) for q,z in p.items())
    op=f(H.c)*np.eye(3)+sum(f(k)*np.outer(V[i],V[j].conj()) for (i,j),k in H.B.items())
    return np.trace(op@A)
def tests(d,u,V,A):
    g=list(four.qgram(d,1,1/12,.4,4))
    ids=set(z for _,_,cols in g for col in cols for z in col)
    zero=list(four.zeroes(2*d+1,1))
    row=set(ids).union(*(set(C) for C in zero))
    err=0.;n=0
    B=np.eye(3)/3
    for key in sorted(row):
        k,*m=key
        for z in four.usable(key,1):
            t=rng.permutation(9)
            x=0
            for i in t[3:]:
                v=list(t[:3]);v.insert(z,i)
                h=op(m,V[v])
                x+=u[i]*np.trace(h@(A[v[0]] if k==0 else B)).real
            x*=np.prod(u[t[:3]])
            y=0
            for e,j,H in collapse.contract(key,z):
                y+=np.prod(u[t[:3]]**e)*eval3(H,V[t[:3]],B if j==3 else A[t[j]])
            err=max(err,abs(y-x));n+=1
    print('contractions',n,err);assert err<1e-10
if __name__=='__main__':
    d=int(sys.argv[1])
    u,V,A=setup()
    equal(d,V[:4]);tests(d,u,V,A)
