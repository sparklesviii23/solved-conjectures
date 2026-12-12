"""Gram template in the two free contact weights and the three-ray geometry."""
from forms import *
import numpy as np
from scipy import sparse
import scipy.linalg as la
from time import perf_counter as clock
import os,sys
def sym(y):
    return [[z[k].perm(swap) for k in swap] for z in y]
def monomials(vals):
    for (p,q),value in vals.items():
        for key,z in expand(value):
            if z:yield (p,q,*key),z
def normal_data(D,H,M,alpha,deg,slack=False):
    for i,op in enumerate(normalcols(D,H,M,slack)):
        yield ('W',i),0,[dict(expand(op))]
    for key,n,vs in gramcols((0,0,0),deg,{(0,0):alpha/(1-2*alpha)},alpha):
        yield key,n,vs
def fixed(c,a,b,D,alpha):
    ratio={(i,j):(1 if j==c[2] else alpha/(1-2*alpha)) for i in c for j in c}
    for key,n,cols in gramcols(c,D,ratio,alpha):
        yield ('fixed',a,b,D,key),n,[{(a,b,*key1):z for key1,z in col.items()} for col in cols]
def raw(D,scalar):
    for bi,(n,ops) in enumerate(atable(D,scalar)):yield bi,n,ops
def polys(name,G,poly,D,alpha,types='TBSR'):
    # G a nonnegative multiplier, poly a list of weight monomials.
    c=(0,1,2)
    ratio={(i,j):(1 if j==2 else alpha/(1-2*alpha)) for i in c for j in c}
    for mode,i,j in orbits(c):
        if mode not in types:continue
        for bi,n,ops in raw(D,mode=='R'):
            V=[];Z=[]
            for Op in ops:
                pair=blank()
                apply(pair,c,mode,i,j,Op,ratio,alpha)
                V.append(dict(expand(pair)))
                Z.append(dict(expand(sym(pair))))
            K=n*len(poly)
            cols=[]
            for a in range(K):
                x,y=poly[a//n];h=a%n
                for b in range(a+1):
                    r,s=poly[b//n];t=b%n
                    u,v=max(h,t),min(h,t)
                    k=u*(u+1)//2+v
                    m=2 if h==t and a!=b else 1
                    col={}
                    for l,p,q in G:
                        f=x+r+p;g=y+s+q
                        assert f<=2 and g<=2 and f+g<=3
                        if f>=g:
                            for key,z in V[k].items():
                                idx=(f,g,*key);col[idx]=col.get(idx,0)+z*(m*l)
                        if g>=f:
                            for key,z in Z[k].items():
                                idx=(g,f,*key);col[idx]=col.get(idx,0)+z*(m*l)
                    cols.append(col)
            yield (name,mode,i,j,bi),K,cols
def atom_weights(a,M,D,H,alpha,base,side,tail,kind=0):
    for j,w0 in enumerate(mixed(a,M,D,H)):
        yield ('W',j),0,[dict(monomials(w0))]
    # A nonnegative constant at the anchor
    yield ('constant',),1,[{(0,0,4,0,0):1}]
    yield from fixed((0,0,1),1,1,base,alpha)
    yield from polys('u',[(1,1,0)],[(0,0),(0,1)],side,alpha)
    yield from polys('uv3',[(3,1,1),(-1,2,1)],[(0,0)],tail,alpha)
    yield from polys('u3',[(3,1,0),(-1,2,0)],[(0,0)],tail,alpha)
    yield from polys('u2',[(1,2,0)],[(0,0)],tail,alpha)
    if kind:
        yield from polys('one',[(1,0,0)],[(0,0),(1,0)],tail,alpha,'SR')
        yield from polys('3u',[(3,0,0),(-1,1,0)],[(0,0),(0,1)],tail,alpha)
    if kind>=2:
        yield from polys('both',[(1,0,0)],[(0,0),(1,0),(0,1)],tail,alpha)
        yield from polys('3uv',[(9,0,0),(-3,1,0),(-3,0,1),(1,1,1)],[(0,0)],tail,alpha)
def assemble(seq):
    # Assemble sparse triplets, one block at a time
    from array import array
    ids={};r=array('i');c=array('i');z=array('d');sc=[];tr=[];keys=[];s=[]
    k=0;free=0
    for key,n,cols in seq:
        if n>0:
            s.append(n);keys.append(key)
            assert len(cols)==n*(n+1)//2,(key,n,len(cols))
            for a in range(n):
                sc.extend([2**-.5]*a+[1.]);tr.extend([0.]*a+[1.])
        else:free+=1
        for col in cols:
            for a,b in col.items():
                if b:
                    r.append(ids.setdefault(a,len(ids)));c.append(k);z.append(float(b))
            k+=1
    X=sparse.csr_matrix((np.asarray(z),(np.asarray(r),np.asarray(c))),shape=(len(ids),k));sc=np.array(sc);tr=np.array(tr)
    return X[:,:free].toarray(),(X[:,free:]@sparse.diags(sc)).tocsr(),s,keys,sc,tr,list(ids)
def select(C,B,ids):
    # Independent equality rows within each weight coefficient.
    bar=sparse.hstack([sparse.csr_matrix(C),B]).tocsr()
    groups={}
    for i,t in enumerate(ids):groups.setdefault(t[:2] if len(t)==5 else (0,0),[]).append(i)
    ix=[]
    for key,rows in groups.items():
        V=bar[rows,:];G=(V@V.T).toarray()
        d=1/np.maximum(np.sqrt(G.diagonal()),1.e-14)
        _,R,p=la.qr(G*d[None,:]*d[:,None],pivoting=True)
        take=sum(abs(R.diagonal())>1e-10)
        if os.getenv('RANK'):print('group',key,len(p),take,flush=True)
        ix.extend(np.array(rows)[p[:take]])
    return np.array(sorted(ix),int)
def info(seq):
    t0=clock()
    C,B,s,keys,sc,tr,ids=assemble(seq)
    print('assembled',C.shape,B.shape,len(s),max(s),B.nnz,'time %.3f'%(clock()-t0),flush=True)
    ix=select(C,B,ids)
    print('rank',len(ix),'time %.3f'%(clock()-t0),flush=True)
    return (C,B,s,keys,sc,tr,ix)
def setup(a,M,D,H,alpha,od,b,s,t,k=0):
    p=info(normal_data(D,H,M,alpha,od))
    q=info(atom_weights(a,M,D,H,alpha,b,s,t,k))
    return p,q
if __name__=='__main__':
    data=setup(.17,2.33,2,2,1/12,*map(int,sys.argv[1:]))
