"""Polynomial bookkeeping for mixed color triple inequalities."""
from pathlib import Path
import sys,itertools,functools
from fractions import Fraction as F
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'qutrit-projected-sos'))
from verify import A, I, X, Y, Z, G, P, one, xx, base, det, minor, normal, outer, SB, realpoly, herm, w
from verify import blocks as matrix_blocks
perms=list(itertools.permutations(base))
def group(c):
    return [r for r in perms if all(c[i]==c[r[i]] for i in base)]
def potentials(D=2,extra=2,r=F(1,3)):
    # (target slot, operator), one orientation, before summing over assignments
    h=[G[0,2]*G[2,0]-r,G[1,2]*G[2,1]-r,herm(0,1,2).tr()*F(1,2)-xx*r]
    mats=[M*z for M in (I,Y) for z in h]
    mats.extend([Z-I*r,herm(1,2)*F(1,2)-Y*r,herm(1,0,2)*F(1,2)])
    b=one
    for _ in range(D+1):
        for M in mats:yield 0,M*b
        b=b*(2*xx-1)
    b=one
    for _ in range(D+2):
        for M in (I,Y):yield 0,M*b
        b=b*(2*xx-1)
    b=(2*xx-1)*(2*xx-1)
    for _ in range(extra):
        yield 2,I*b
        b=b*(2*xx-1)
def forms(c,D=2,extra=2):
    # distinct label colors, sorted c. Full parameter vector later indexed by ordered color pairs.
    p=list(potentials(D,extra))
    for a,b in sorted(set((c[i],c[j]) for i,j,k in perms)):
        rs=[r for r in perms if c[r[0]]==a and c[r[1]]==b]
        for j,(idx,M) in enumerate(p):
            Fm=[A(),A(),A()]
            for r in rs:
                l=r[idx];Fm[l]=Fm[l]+M.perm(r)
            yield (a,b,j),Fm
@functools.lru_cache(None)
def blocks(D,is_scalar):
    if not is_scalar:return list(matrix_blocks(D))
    bs=[]
    for k,gn,g,it in SB.blocks(D):
        if k!='sca':continue
        if sum(abs(i) for i in SB.charge(it[0][-1]))>2:continue
        bs.append((k,realpoly(g),it))
    return bs
def atom(k,g,it,jt):
    _,a,e=it;_,b,f=jt
    m=g*P({sum((e[z]+f[z^1])*16**z for z in range(6)):1})
    if k=='sca':return I*m
    i,j='XYZ'.index(a),'XYZ'.index(b)
    if k=='vec':return outer(i,j)*m
    assert k=='nrm'
    return normal(i,j)*m
def orbits(c):
    H=group(c)
    for mode in 'TBSR':
        seen=set()
        for i,j,k in perms:
            sig=(i,j) if mode in ('B','R') else (i,)
            if sig in seen:continue
            for r in H:seen.add(tuple(r[h] for h in sig))
            yield mode,i,j
def apply(out,c,mode,i,j,M,ratio,alpha):
    # out = effects T and projected costs Y. ratio(color i, color j) = lo_i/hi_j.
    T,Y=out
    for r in group(c):
        k,l=r[i],r[j]
        W=M.perm(r)
        if mode=='T':
            T[k]=T[k]+W
            Y[k]=Y[k]+W-I*(W.tr()*alpha)
        elif mode=='B':
            Y[k]=Y[k]+I*(W.tr()*(1-2*alpha))-W
            Y[l]=Y[l]+W-I*(W.tr()*alpha)
        elif mode=='S':Y[k]=Y[k]+W
        else:
            assert mode=='R'
            Y[k]=Y[k]+W
            Y[l]=Y[l]-W*ratio[c[k],c[l]]
def blank():return [[A(),A(),A()],[A(),A(),A()]]
def polynomials(op,exclude=-1):
    # put scalar part in normal form by det I = V adj V*, then compress
    c=P(op.c);h=P();abc=1+16**2+16**4
    while True:
        d=P((k-abc,v) for k,v in c.items() if all((k>>l)&15 for l in (0,8,16)))
        if not d:break
        h=h+d;c=c-d*det
    yield 0,c
    for i,j in G:
        if i not in (exclude,) and j!=exclude:yield 1+i*3+j,op.B.get((i,j),P())+h*minor(j,i)
def expand(out):
    T,Y=out
    U=T[0]+T[1]+T[2]
    for key,q in polynomials(U-I*T[0].tr()):
        for mon,z in q.items():yield (0,key,mon),z
    for k in (1,2):
        for mon,z in (T[k].tr()-T[0].tr()).items():yield (1,k,mon),z
    for i in base:
        for key,q in polynomials(Y[i],i):
            for mon,z in q.items():yield (2+i,key,mon),z
@functools.lru_cache(None)
def atable(D,is_scalar):
    result=[]
    for k,g,it in blocks(D,is_scalar):
        U=[]
        for i,x in enumerate(it):
            for j,y in enumerate(it[:i+1]):
                M=atom(k,g,x,y)
                if i!=j:M=M+atom(k,g,y,x)
                U.append(M)
        result.append((len(it),U))
    return result
def gramcols(c,D,ratio,alpha):
    for mode,i,j in orbits(c):
        for ib,(sz,ms) in enumerate(atable(D,mode=='R')):
            cols=[]
            for M in ms:
                out=blank()
                apply(out,c,mode,i,j,M,ratio,alpha)
                cols.append(dict(expand(out)))
            yield (mode,i,j,ib),sz,cols
