"""Exact certificate of a polynomial on contact probabilities and the Gram variables."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-anchor-weights')]
from theorem import read_matrix,correction,load,blocks,atom
from moment3 import *
import gzip,json
if not __debug__:raise RuntimeError('Assertions required')
def schemes(a,b,c,k):
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    mono=[ZERO]
    yield full,[(1,UVW)],mono,a
    yield ab,[(1,UV)],mono,b
    yield bc,[(1,U)],[ZERO,V,W],b
    yield asym,[(3,UV),(-1,UUV)],mono,c
    yield asym,[(3,U),(-1,UU)],mono,c
    yield bc,[(1,UU)],mono,c
    if k>=1:
        yield bc,[(3,ZERO),(-1,U)],[ZERO,V,W],c
        yield full,[(1,ZERO)],[ZERO,U,V,W],c
        yield bc,[(3,UV),(-1,UVW)],mono,c
def params(data):
    v=F(data['v']);alpha=(1-v)/3
    D,inc,a,b,c,k=data['dims']
    assert all(type(z) is int for z in data['dims'])
    assert 0<v<1 and 1<=D<=3 and inc in (0,1)
    assert a in (8,10,12) and b in (6,8,10,12) and c in (6,8,10) and k in (0,1,2)
    m=F(data['lo'])
    assert 1/(1/alpha-2)<=m<=1
    return v,alpha,D,inc,a,b,c,k,m
def specs(data):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    for colors,co,poly,d in schemes(a,b,c,k):
        shifts=[(md,i,j) for md in 'LH' for op,i,j in orbits(colors) if op=='S'] if inc else []
        for mode,i,j in list(orbits(colors))+shifts:
            yield mode,i,j,co,poly,d
    if k>=2:
        for e,inds in [(U,[0,1]),(UV,[0,2])]:
            for i in inds+([3] if inc else []):
                yield 'P',i,0,[(1,e)],[ZERO],c
def sizes3(data):
    for mode,i,j,co,poly,d in specs(data):
        for kind,g,rows in blocks(d,mode in 'RLH'):
            yield len(poly)*len(rows)
def values(it,poly,d,scalar):
    out={}
    for kind,g,rows in blocks(d,scalar):
        n=len(rows)
        A0=read_matrix(it,len(poly)*n)
        for ia,x in enumerate(poly):
            for ib,y in enumerate(poly):
                if ib>ia:continue
                M=A()
                for r,b1 in enumerate(rows):
                    for s,b2 in enumerate(rows):
                        u=ia*n+r;v=ib*n+s
                        h=A0[max(u,v)][min(u,v)]
                        if ia!=ib:h+=A0[ia*n+s][ib*n+r]
                        if h:M=M+atom(kind,g,b1,b2)*h
                a=add(x,y);out[a]=out.get(a,A())+M
    return out
def perms3(e):
    ep=tuple(sorted(e,reverse=True))
    assert ep in E
    for r in perms:
        if e==tuple(ep[i] for i in r):yield ep,r
def addop(C,e,i,H):
    for ep,r in perms3(e):
        op=H.perm(r)
        if i==3:
            assert not op.B
            C[ep][1]=C[ep][1]+op.c
        else:
            Y=C[ep][0][1]
            Y[r[i]]=Y[r[i]]+op
def base3(data):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    C={e:box() for e in E}
    assert all(type(t) is int for t in data['z'])
    for h,terms in zip(data['z'],generate(D,inc),strict=True):
        for e,i,H in terms:addop(C,e,i,H*h)
    return C
def remaining(data):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    C=base3(data);R=1/alpha-2
    h=F(data.get("hi",m))
    assert m<=h<=1
    assert all(type(t) is int for t in data['gram'])
    it=iter(data['gram'])
    ratio={(i,j):1/R for i in base for j in base}
    for mode,i,j,co,poly,d in specs(data):
        for x,V0 in values(it,poly,d,mode in 'RLH').items():
            for mul,w in co:
                e=add(x,w);Y=V0*mul
                if mode=='P':
                    addop(C,e,i,I*(Y.tr()*3))
                    for z,t in enumerate((U,V,W)):
                        u=Y.c+sum((M*G[l,z]*G[z,r] for (r,l),M in Y.B.items()),P())
                        addop(C,add(e,t),i,I*(u*(-1)))
                elif mode in 'LH':
                    s=1 if mode=='L' else -1
                    addop(C,e,i,Y*s)
                    addop(C,e,3,Y*((-s)*(m if s==1 else h*R)))
                else:
                    for ep,r in perms3(e):
                        apply(C[ep][0],(0,1,2),mode,r[i],r[j],Y.perm(r),ratio,alpha)
    assert next(it,None) is None
    return C
def err3(data,detail=False):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    scale=data['scale'];delta=data['z'][-1]
    assert type(scale) is int and scale>0 and delta>0
    C=remaining(data);R=1/alpha-2
    charges={}
    for e,(operators,z) in C.items():
        h=correction(operators,alpha)
        # product of the three upper bounds on sums of powers of 9p
        zerr=sum(map(abs,z.values()))
        if not inc:assert zerr==0
        cost=sum(a*(R if t==0 else 1) for a,t in zip(h,e))+zerr
        for t in e:cost*=9*3**max(0,t-1)
        cost=F(cost,len(group(e)))
        charges[e]=cost
        if detail:print('powers',e,'charge',float(cost/scale),flush=True)
    net=F(84*delta-sum(charges.values()),scale)
    return net
def check3(data):
    net=err3(data,True)
    print('v',F(data['v']),'minimum/mean',str((F(data['lo']),F(data.get('hi',data['lo'])))) if data['dims'][1] else 'unrestricted','net',net,'decimal',float(net),flush=True)
    assert net>0
    return net
if __name__=='__main__':check3(load(sys.argv[1]))
