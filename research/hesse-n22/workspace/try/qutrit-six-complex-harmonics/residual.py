"""Complementary conditional kernels and rank tests, u_i = 3 a_i."""
import together as t
from together import *
from itertools import combinations as choose,product
var=os.getenv
assert N==6
def E(*indices):return tuple(indices.count(i) for i in range(N))
def edges(x):return tuple(divmod(z,4) for z in x)
def mat(k,b,c):
    for z,(i,j,x) in four.pair(k,b,c):yield z,canon(i,j,edges(x))
@memo(None)
def determinant(l):
    # det(3 I - sum u_j P_j) for the first l labels
    return [(v*3**(3-h)*(-1)**h,E(*p),edges(x)) for h in range(4)
               for p in choose(range(l),h) for v,x in four.detterms(p,p)]
@memo(None)
def adj(l,r,s):
    # <r|adj(3I-sum u_j P_j)|s>
    ans=[]
    for h in range(3):
        for p in choose(range(l),h):
            for v,(i,j,x) in four.adj(p,p):
                w=edges(x)+(((r,s),) if i<0 else ((r,i),(j,s)))
                ans.append((v*3**(2-h)*(-1)**h,E(*p),w))
    return ans
def plus(e,f):return tuple(i+j for i,j in zip(e,f))
def inc(m,y):return unit(canon(m[0],m[1],m[2]+y))
def power(k,row,u):
    a,x=row
    return (u in a)+sum(int(z//4==u)+int(z%4==u) for z in x)
def mono(x):return ((2,3),)*max(0,x)+((3,2),)*max(0,-x)
def kernels2(order,al):
    masks=[int(q) for q in var('MASKS','0').split(',')]
    for mode in var('MEAS','SBR'):
        for k in (['sca'] if mode=='R' else ['col','nor','sca']):
            for v in map(int,var('TENSOR','0').split(',')):
                for _,g in kernels.sample_groups(k,order-abs(v)//2,2,[1+v]):
                    if not v:g=[a for a in g if power(k,a,2)>=3]
                    if not g:continue
                    for mask in masks:
                        outside=E(*(i for i in (0,1) if mask>>i&1))
                        cols=[]
                        for j,b in enumerate(g):
                            for i,c in enumerate(g[:j+1]):
                                # Work in the quotient by conjugation & endpoint exchange
                                # and use the exact 4 vs 12 diagonal multiplicity.
                                h=1+int(i!=j);out={}
                                def charge(f,w,u):
                                    e=plus(outside,f)
                                    a0,a1,x=w
                                    four.occurs((a0,a1,tuple(4*p+q for p,q in x)))
                                    push(out,operation(mode,0,1,w,e,al),u*h)
                                for s,m in mat(k,b,c):
                                    for z,f,x in determinant(2):
                                        charge(plus(f,E(2)),inc(m,x),s*Q(z,N-3))
                                    for z,f,x in adj(2,2,2):
                                        charge(plus(f,E(2,2)),inc(m,x),-s*Q(z,N-3))
                                for s,m in mat(k,b,kernels.other(c)):
                                    for z,f,x in adj(2,2,3):
                                        charge(plus(f,E(2,3)),inc(m,x+mono(v)),-s*z)
                                cols.append(out)
                        yield ('res',mode,k,v,mask),len(g),cols
def zeros(order):
    seen=set()
    for k in range(3):
        for i,j in ([(-1,-1)] if k==2 else [(-1,-1)]+list(product(range(4),repeat=2))):
            mask=tuple(int(a==j)-int(a==i) for a in range(4))
            for x,ch in four.mons(order):
                if mask!=ch:continue
                m=canon(i,j,edges(x));H={}
                for z,e,y in determinant(4):
                    push(H,reduced(k,e,inc(m,y)),z)
                if H:
                    w=tuple(sorted(H.items()))
                    if w not in seen:
                        seen.update([w,tuple((a,-c) for a,c in w)])
                        yield ('d4',k,i,j,x),0,[H]
def injection(d,a,b,c,alpha):
    if var('D4'):yield from zeros(int(var('D4')))
    yield from baseline(d,a,b,c,alpha)
    if var('PAIR'):yield from kernels2(int(var('PAIR')),alpha)
    if var('EXTRA'):
        import pairspin
        for key,n,cols in pairspin.make(d,alpha,.4,12):
            yield ('quartet',key),n,[transform4(q) for q in cols]
    if var('ANG'):
        from many import harmonic
        yield from harmonic()
baseline=t.blocks
def setup():
    t.blocks=injection
if __name__=='__main__':
    setup()
    go(*map(int,sys.argv[1:]))
