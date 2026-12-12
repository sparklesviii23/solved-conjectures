"""Algebraic lifting of true projective polar and anchored losses.
For discovery only. The problem reduction and formulas are proved in Result.md.
"""
import spherical,fit,pool,sdp,solver,quartic
from moment3 import *
import os,sys,functools,itertools
def mul(A0,B0):
    # Product of open words and scalar identity terms.
    out=A0*B0.c+A(B={k:t*A0.c for k,t in B0.B.items()})
    for (i,j),t in A0.B.items():
        for (u,v),f in B0.B.items():
            out=out+outer(i,v)*(t*G[j,u]*f)
    return out
S=sum((G[i,j]*G[j,i] for i,j in [(0,1),(1,2),(2,0)]),P())
K=3-S
T2=1-G[1,2]*G[2,1]
L=1-xx
H=1-G[0,2]*G[2,0]
def polar(alpha):
    # (q degree,g degree) -> coefficient matrix, at mark 0 after compression.
    B=Y+Z
    N=I*T2-B+herm(1,2)
    C=mul(mul(N,X),B)+mul(mul(B,X),N)
    d=mul(mul(B,X),B)
    return {(0,0):(N*3+d-I*((K*3+det)*alpha))*det,
            (1,0):(N-I*(K*alpha))*(det*2),
            (0,1):C*(-1)-I*(det*(6*alpha)),
            (1,1):I*(det*(-2*alpha))}
def anchor(alpha):
    # Scale 2*rho. Include one copy at 0 and two copies at 1 via the neighbor swap.
    Q=I-X
    C=mul(mul(Q,Y*H-Z*L),Q)
    return [{(1,0):I*(-2*alpha)},{(0,0):C*2,(1,0):Q*2-I*(4*alpha)}]
def plus(t,u):return t[0]+u[0],t[1]+u[1]
def collect(t,a,h):
    if a not in t:t[a]=h
    else:t[a]=t[a]+h
@functools.lru_cache(None)
def reduce_power(md,a,b):
    if md=='A':
        assert not b
        if a<2:return {(a,0):one}
        lin=[(a-2,0,L*H*det)]
    else:
        if a>=2:lin=[(a-2,b,K),(a-2,b+1,one*2)]
        elif b>=2:lin=[(a,b-2,det*3),(a+1,b-2,det*2)]
        else:return {(a,b):one}
    out={}
    for i,j,r in lin:
        for t,h in reduce_power(md,i,j).items():collect(out,t,h*r)
    return out
def shift(md,F,exp,weight):
    out={}
    for t,X in F.items():
        for z,g in reduce_power(md,*plus(t,exp)).items():collect(out,z,X*(weight*g))
    return out
def matrix_col(md,terms,e=UVW):
    # Keep anchor index carried by the non-polynomial rho. The polar pair q,g
    # are invariant under every permutation of the three slots.
    by={}
    for i,t,X in terms:
        for u,r in mapto(e):
            tag=0 if t==(0,0) else (md,t,r[0] if md=='A' else -1)
            key=(u,tag,r[i])
            collect(by,key,X.perm(r))
    out={}
    for (u,tag,i),M in by.items():
        for a,p in polynomials(M,i):
            for m,z in p.items():
                if z:out[(u,tag,2+i,a,m)]=z
    return out
def localizers(md):
    yield 'one',{(0,0):1},0
    if md=='A':
        yield 'rho',{(1,0):1},5
        yield '1-rho',{(0,0):1,(1,0):-1},5
        return
    yield 'q',{(1,0):1},2
    yield '3-q',{(0,0):3,(1,0):-1},2
    yield 'g',{(0,1):1},4
    yield 'q-g',{(1,0):1,(0,1):-1},4
def data(md,d,scalar=False):
    for name,l,level in localizers(md):
        feat=[((0,0),0),((1,0),5 if md=='A' else 2)]
        if md=='P':feat.extend([((0,1),4),((1,1),6)])
        if d-level<1:continue
        for k,gn,g,it in SB.blocks(d-level):
            if k not in (['sca'] if scalar else ['vec','nrm','sca']):continue
            if gn!='1':continue
            if sum(abs(t) for t in SB.charge(it[0][-1]))>2:continue
            w={'sca':1,'vec':2,'nrm':3}[k]
            items=[(ex,x) for ex,wt in feat for x in it if w+2*sum(x[-1])+2*wt+level<=d]
            if not items:continue
            if not scalar and name=='one' and all(t[0]==(0,0) for t in items):continue
            yield k,l,items
def slack(md,D,e=UVW):
    for mark in range(2 if md=='A' else 1):
        for k,g,rows in data(md,D):
            cols=[]
            for a,(t,p) in enumerate(rows):
                for b,(v,q) in enumerate(rows[:a+1]):
                    M=atom(k,one,p,q)
                    if a!=b:M=M+atom(k,one,q,p)
                    f=shift(md,{exp:M*num for exp,num in g.items()},plus(t,v),one)
                    cols.append(matrix_col(md,[(mark,u,A) for u,A in f.items()],e))
            yield ('slack',md,mark,k),len(rows),cols
def true(md,al,level=1,e=UVW):
    terms=[polar(al)] if md=='P' else anchor(al)
    if level<2:
        yield (md,'true'),1,[matrix_col(md,[(i,t,X) for i,Y in enumerate(terms) for t,X in Y.items()],e)]
        return
    for k,g,rows in data(md,level,True):
        cols=[]
        for a,(t,p) in enumerate(rows):
            for b,(v,q) in enumerate(rows[:a+1]):
                M=atom(k,one,p,q)
                if a!=b:M=M+atom(k,one,q,p)
                def total():
                    for i,Y in enumerate(terms):
                        for ex,num in g.items():
                            for r,X in shift(md,Y,plus(plus(t,v),ex),M.c*num).items():
                                yield i,r,X
                cols.append(matrix_col(md,total(),e))
        yield (md,'true'),len(rows),cols
original=quartic.gram
def gram(D,inc,alpha,m,a,b,c,k=0):
    yield from original(D,inc,alpha,m,a,b,c,k)
    for md in os.getenv('TYPE','PA'):
        yield from true(md,alpha,int(os.getenv('LEV',1)))
        yield from slack(md,int(os.getenv('EXT',8)))
def init():
    os.environ.setdefault('UNIT','2')
    os.environ.setdefault('MINORS','1')
    os.environ.setdefault('Q','2')
    quartic.gram=gram
    return pool.setup()
if __name__=='__main__':
    v,d,a,b,c=sys.argv[1:]
    init().fit(int(d),0,float(v),.4,int(a),int(b),int(c))
