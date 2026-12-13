"""Couple the marked pair calculation to assignments on three ordinary labels."""
import algebra
from mixed import *
import mixed as master
from fractions import Fraction as Q
import numpy as np
from scipy import sparse
from time import perf_counter as clock
C3=(0,0,0)
def triout(T,S):
    A=T[0].tr()
    D=T[0]+T[1]+T[2]-I*A
    # After full symmetrization the other slot balances and costs follow by permutation.
    for i,W,p in [(0,D,-1),(1,S[0],0)]:
        for key,g in polynomials(W,p):
            for m,z in g.items():yield (i,key,m),z
def all3(mode,i,j,M,a):
    terms=blank()
    apply(terms,C3,mode,i,j,M,{(0,0):a/(1-2*a)},a)
    return dict(triout(*terms))
def tripleg(d,a):
    for mode,i,j in orbits(C3):
        for h,(n,ms) in enumerate(atable(d,mode=="R")):
            yield ("third",mode,h),n,[all3(mode,i,j,M,a) for M in ms]
edges=[(0,1),(1,0),(1,2),(2,1),(2,0),(0,2)]
def mkmon(i,j,L):
    c=I if i<0 else algebra.outer(i,j)
    p=one
    for a,b in L:p=p*G[a,b]
    return c*p
def count(k,item):
    _,index,e=item
    return (e[2]+e[5]+int(k=='vec' and index=='Z'),
            e[3]+e[4]+int(k=='nrm' and index!='Z'))
@memo(None)
def change(i,j,m,t):
    # Evaluate a homogeneous-linear term of W=P_2 at X (t=0), Y (t=1) or I (t=3).
    ed=[e for a,e in enumerate(edges) for _ in range((m>>(a*4))&15)]
    src=[a for a,b in ed if b==2]
    dst=[b for a,b in ed if a==2]
    left=len(src)+int(i==2)
    right=len(dst)+int(j==2)
    assert left==right<=1,(i,j,m,t)
    if t<2:
        u=lambda x:t if x==2 else x
        return mkmon(u(i),u(j),[(u(a),u(b)) for a,b in ed])
    base=[(a,b) for a,b in ed if a!=2 and b!=2]
    if left==0:return mkmon(i,j,base)*3
    if i==j==2:return mkmon(-1,-1,base)
    if i==2:return mkmon(dst[0],j,base)
    if j==2:return mkmon(i,src[0],base)
    return mkmon(i,j,base+[(src[0],dst[0])])
def substitute(M,t):
    D=A()
    for (i,j),g in [((-1,-1),M.c)]+list(M.B.items()):
        for m,c in g.items():D=D+change(i,j,m,t)*c
    return D
def transfers(d,a):
    lo,hi=3-Q(env("B")),3-Q(env("A"))
    UV=mul(U,V)
    top=min(Q(1),3-lo)
    low=3-hi
    for k,g,t in blocks(d,False):
        outside=g not in [one,1-xx]
        for nu in [(0,0),(1,0),(0,1)]:
            if outside and sum(nu):continue
            items=[z for z in t if count(k,z)==nu]
            if not items:continue
            deg=1 if outside or sum(nu)>0 else 0
            pairs=[[],[]];tri=[[],[]]
            for i,l in enumerate(items):
                for j,q in enumerate(items[:i+1]):
                    M=atom(k,g,l,q)
                    if i!=j:M=M+atom(k,g,q,l)
                    if deg:
                        D=substitute(M,3)
                        L=substitute(M,0)
                        R=substitute(M,1)
                        # Upper and lower evaluations on sum of three remaining ordinary labels.
                        up=D-M*low
                        down=D-M*top
                    else:
                        up,down=M*hi,M*lo
                        L=R=M
                    for e,F in enumerate([up,down]):
                        sg=1-2*e
                        pp=orient(0,[(UV,F*sg),(mul(UV,U),L*(-sg)),(mul(UV,V),R*(-sg))])
                        pairs[e].append(pp)
                        tri[e].append(all3('S',0,1,M*(-sg),a))
            for e in range(2):
                yield ('link',k,nu,e),len(items),pairs[e],tri[e]
def linked(d,dagree,a):
    start=clock()
    data=list(transfers(dagree,a))
    def aux(a):
        if int(env("MIX",0)):yield from master.stronger(a)
        else:
            yield from marked.aux(a)
            if int(env("HS",0)):yield from master.liftweights(int(env("HS")),env("TYPES","SBRT"))
        for k,n,b,c in data:yield k,n,b
    tensor.auxiliary=aux
    C,B,s,keys,sc,tr,ix=setup(d,a)
    def attach():
        for k,n,b,c in data:yield k,n,c
        yield from tripleg(dagree,a)
    _,D,w,other,sc1,tr1,_=sdp.wt.assemble(attach())
    m=sum(n*(n+1)//2 for _,n,_,_ in data)
    tail=0
    for key,n in zip(reversed(keys),reversed(s)):
        if key[0]=='link':break
        tail+=n*(n+1)//2
    before=B.shape[1]-tail-m
    assert np.array_equal(sc[before:before+m],sc1[:m])
    r=rankselect(np.zeros((D.shape[0],0)),D)
    D=D[r]
    print('triples',D.shape,'linked',len(data),m,'offset',before,'time',clock()-start,flush=True)
    Dr=sparse.hstack([sparse.csr_matrix((len(r),before)),D[:,:m],sparse.csr_matrix((len(r),tail)),D[:,m:]])
    rows=sparse.vstack([sparse.hstack([B,sparse.csr_matrix((len(C),D.shape[1]-m))]),Dr]).tocsr()
    C=np.vstack([C,np.zeros((len(r),C.shape[1]))])
    return C,rows,s+w[len(data):],keys+other[len(data):],np.r_[sc,sc1[m:]],np.r_[tr,tr1[m:]],np.arange(len(C))
def go():
    d,d3=map(int,sys.argv[1:])
    a=(1-Q(env("VIS",".79313")))/3
    info=linked(d,d3,a)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
if __name__=="__main__":go()
