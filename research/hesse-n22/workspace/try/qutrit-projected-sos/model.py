"""Gram SOS pilot. Polynomial variables a=XY, b=YZ, c=ZX and conjugates."""
import sys,itertools,functools,os
from collections import defaultdict
from time import perf_counter
import sos_blocks as SB
class P(dict):
    def __add__(a,b):
        if not isinstance(b,P):b=P({0:b}) if b else P()
        c=P(a)
        for k,v in b.items():
            w=c.get(k,0)+v
            if w:c[k]=w
            elif k in c: del c[k]
        return c
    __radd__=__add__
    def __neg__(a):return P((k,-v) for k,v in a.items())
    def __sub__(a,b):return a+(-b)
    def __rsub__(a,b):return (-a)+b
    def __mul__(a,b):
        if not isinstance(b,P):return P((k,v*b) for k,v in a.items()) if b else P()
        out=defaultdict(int)
        for i,v in a.items():
            for j,w in b.items():out[i+j]+=v*w
        return P((k,v) for k,v in out.items() if v)
    __rmul__=__mul__
    def perm(a,r):return P((rekey(k,r),v) for k,v in a.items())
    def star(a):return P((ck(k),v) for k,v in a.items())
def ck(k):return ((k&0x0f0f0f)<<4)+((k&0xf0f0f0)>>4)
base=(0,1,2);flip=(0,2,1);rot=(1,2,0);back=(2,0,1);yx=(1,0,2)
edges=[(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]
@functools.lru_cache(None)
def rekey(k,r):
    return sum(((k>>(4*j))&15)<<(4*edges.index((r[u],r[v]))) for j,(u,v) in enumerate(edges))
one=P({0:1});G={(i,j):(one if i==j else P({16**edges.index((i,j)):1})) for i,j in itertools.product(base,repeat=2)}
xx=G[0,1]*G[1,0]
det=one-sum(G[i,j]*G[j,i] for i,j in edges[::2])+G[0,1]*G[1,2]*G[2,0]+G[0,2]*G[2,1]*G[1,0]
def minor(i,j):
    a,b=[k for k in base if k!=i];c,d=[k for k in base if k!=j]
    return (-1)**(i+j)*(G[a,c]*G[b,d]-G[a,d]*G[b,c])
# phi_i=conj(cross(v_(i+1),v_(i+2))) ; tr phi_i phi_j* = adj(G)_{ji} = cofactor_{ij}
class Op:
    def __init__(s,N,tr):s.N=N;s.tr=tr
    def __add__(s,b):return Op({ij:q+b.N[ij] for ij,q in s.N.items()},s.tr+b.tr)
    def __sub__(s,b):return s+b*(-1)
    def __mul__(s,p):return Op({ij:q*p for ij,q in s.N.items()},s.tr*p)
    def perm(s,r):
        return Op({(r[i],r[j]):q.perm(r) for (i,j),q in s.N.items()},s.tr.perm(r))
    def sym(s):return s+s.perm(flip)
    def proj(s,i,j):
        n=s.N
        return n[i,j]-G[i,0]*n[0,j]-n[i,0]*G[0,j]+G[i,0]*n[0,0]*G[0,j]
I=Op(G,one*3)
def word(*v):
    p=one
    for i,j in zip(v,v[1:]):p=p*G[i,j]
    return Op({(i,j):G[i,v[0]]*p*G[v[-1],j] for i,j in G},p*G[v[-1],v[0]])
def herm(*v):return word(*v)+word(*reversed(v))
def realpoly(g):return P((k,int(v[0])) for k,v in g.items() if v[0])
def atom(kind,g,it,jt):
    _,a,e=it;_,b,f=jt
    m=g*P({sum(x*16**i for i,x in enumerate(e)):1})*P({sum(x*16**(i^1) for i,x in enumerate(f)):1})
    if kind=='sca':return I*m
    if kind.startswith('perp'):return (I-word('XYZ'.index(kind[-1])))*m
    a,b='XYZ'.index(a),'XYZ'.index(b)
    if kind=='vec':return Op({(i,j):G[i,a]*G[b,j]*m for i,j in G},G[b,a]*m)
    assert kind=='nrm'
    return Op({ij:det*m if ij==(a,b) else P() for ij in G},minor(a,b)*m)
def cols(M,mode,alpha):
    # constraints are the N entries of sum_T F - tr(F_X) I and the projected budget
    if mode=='T':
        F=M.sym()
        E=F+F.perm(rot)+F.perm(back)-I*F.tr
        yield 'trace',E.tr
        for ij in [(0,0),(0,1),(1,1),(1,2)]:yield ij,E.N[ij]
        Y=F-I*(F.tr*alpha)
    if mode=='B':
        W=M.perm(yx)
        Y=(W-M+I*(M.tr*(1-2*alpha)-W.tr*alpha)).sym()
    if mode=='S':Y=M.sym()
    if mode=='Z':Y=M
    for ij in [(1,1),(1,2)]:yield ('y',ij),Y.proj(*ij)
def flatten(stream):
    return {(r,k):v for r,p in stream for k,v in p.items() if v}
def potential(n,deg):
    # basis from equal-weight distinct triples
    y=word(1)
    trL=[G[0,2]*G[2,0]*(n-2)-(n/3-1-xx),G[1,2]*G[2,1]*(n-2)-(n/3-1-xx),
        herm(0,1,2).tr*((n-2)/2)-(n/3-2)*xx]
    terms=[M*l for M in [I,y] for l in trL]
    terms.extend([word(2)*(n-2)-I*(n/3)+y,herm(1,2)*(n-2)-y*(2*(n/3-1)),herm(1,0,2)*(n-2)+y*(2*xx)])
    # Last: Y X L = Y X ((n-2)Z - n/3 I + X + Y); Y X Y = x Y.
    for i in range(deg+1):
        for m in terms:yield m.sym()
        terms=[t*(2*xx-1) for t in terms]
    yield (I*(xx-(n/3-1)/(n-1))).sym()
    yield (y-I*(n/3/(n-1))).sym()
def generate(degrees,n,v,pdeg):
    cols0=[];sizes=[];labels=[];a=(1-v)/3
    for m in potential(n,pdeg):cols0.append(flatten(cols(m,'Z',a)))
    nfree=len(cols0)
    cols0.append(flatten(cols(I,'Z',a)))
    for mode,D in zip('TBS',degrees):
        for index,(kind,gn,g,items) in enumerate(SB.blocks(D) if D>=0 else []):
            g=realpoly(g)
            size=len(items);sizes.append(size);labels.append((mode,index))
            for j,it in enumerate(items):
                for i,jt in enumerate(items[:j+1]):
                    m=atom(kind,g,it,jt)
                    if i!=j:m=m+atom(kind,g,jt,it)
                    cols0.append(flatten(cols(m,mode,a)))
    return cols0,sizes,labels,nfree
if __name__=='__main__':
    t=perf_counter()
    d,s,l,n=generate(list(map(int,sys.argv[1:4])),9,.75,2)
    print(len(d),len(set(k for c in d for k in c)),len(s),perf_counter()-t)
