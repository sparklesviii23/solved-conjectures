from plane import *
from collections import defaultdict
from functools import lru_cache as memo
from itertools import product as cross
other=4  # five ordinary labels
RNG=int(env("RNG",3))
U={(1,0):Q(1)}
V={(0,1):Q(1)}
O={(0,0):Q(1)}
def push(d,a,m=1):
    for k,t in a.items():
        z=d.get(k,0)+m*t
        if z:d[k]=z
        elif k in d:del d[k]
    return d
def mul(a,b):
    d={}
    for (i,j),v in a.items():
        for (k,l),w in b.items():push(d,{(i+k,j+l):w},v)
    return d
def sub(a,b):return push(dict(a),b,-1)
def wt(e,t=1):return {e:t}
def flip(b):return {(j,i):t for (i,j),t in b.items()}
def affine(a,b):return push({(0,0):a},b)
def lift(C,a):
    return {(i,j,*z):t*b for (i,j),t in a.items() for z,b in C.items() if t*b}
def combine(d,pair,w):
    for c,u in zip(pair,[w,flip(w)]):push(d,lift(c,u))
def apply2(mode,i,j,M,al):
    out=[]
    for r in [(0,1,2),flipxy]:
        k,l=r[i],r[j]
        W=M.perm(r)
        T,S=blank()
        if mode=='T':
            T[k]=W
            S[k]=W-I*(W.tr()*al)
        elif mode=='B':
            S[k]=I*(W.tr()*(1-2*al))-W
            S[l]=W-I*(W.tr()*al)
        elif mode=='S':S[k]=W
        else:
            assert mode=='R'
            S[k]=W
            S[l]=A()-W*(al/(1-2*al))
        out.append(dict(expand0(T,S)))
    return out
def orient(i,terms):
    d={}
    for W,M in terms:
        combine(d,apply2('S',i,0,M,0),W)
    return d
def monoshift(d,e):
    return {(i+e[0],j+e[1],*keys):t for (i,j,*keys),t in d.items()}
def weights(md):
    u=U;v=V;z=sub(O,u);y1=sub(O,v)
    if md=='1':
        return [O,u,z,v,y1,mul(u,v),mul(z,v),mul(u,y1),mul(z,y1)]
    if md=='min1':return [mul(i,j) for i in [u,z] for j in [v,y1]]
    if md=='min2':return [mul(i,j) for i in [mul(u,u),mul(u,z),mul(z,z)] for j in [mul(v,v),mul(v,y1),mul(y1,y1)]]
    if md=='mid':return [O,u,z,v,y1,mul(u,v),mul(z,v),mul(u,y1),mul(z,y1),mul(u,z),mul(v,y1),mul(u,mul(z,v)),mul(v,mul(y1,u))]
    raise KeyError(md)
def gram(D,al,types,md):
    ws=weights(md)
    for mode,i,j in orbits(c):
        if mode not in types:continue
        for ib,(sz,ms) in enumerate(atable(D,mode=='R')):
            cols=[apply2(mode,i,j,M,al) for M in ms]
            for z,g in enumerate(ws):
                Y=[]
                for t in cols:
                    out={};combine(out,t,g);Y.append(out)
                yield (mode,i,j,ib,z),sz,Y
def moment():
    tri=herm(0,1,2).tr()*Q(1,2)
    ms=[]
    for M in (I,Z):
        ms+=[(0,(M,M*x,M*y)),(0,(M*x,M*x,M*tri))]
    ms+=[(0,(Z*2,herm(0,2),herm(1,2))),(2,(I,I*x,I*y)),(2,(I*x,I*x,I*tri))]
    return ms
def capacity():
    h=[(0,(I,X,Y)),(0,(A()-Z,A()-X,A()-Y))]
    for i,M in [(0,I),(0,Z),(2,I)]:
        h+=[(i,(M,M,M*xx)),(i,(M*(0-x),M*(-1),M*(0-xx)))]
    return h
def powers(d):
    for j in range(d+1):
        m=one
        for k in range(d):m=m*(x if k<j else 1-x)
        yield m
def signblocks(md):
    for i,M in moment():
        G=one
        for d in range(RNG+1):
            for w in ([O,U] if md!='min1' and md!='1' else [O]):
                yield ('zero',d,i),0,[orient(i,[(w,M[0]*G),(mul(w,U),M[1]*G*(-1)),(mul(w,V),M[2]*G*(-other))])]
            G=G*(2*x-1)
    yield ('goal',),0,[orient(2,[(O,I)])]
def capblocks(md):
    for g in powers(RNG):
        for i,M in capacity():
            for w in ([O,U,sub(O,U)] if md not in ('min1','1') else [O]):
                yield ('cap',i),1,[orient(i,[(w,M[0]*g),(mul(w,U),M[1]*g*(-1)),(mul(w,V),M[2]*g*(-other))])]
        g=g*(Q(637415,10**6)-x)
        for i,M in [(0,I),(0,Z),(0,I-Z),(2,I)]:
            for w in weights('min1'):
                yield ('gap',i),1,[orient(i,[(w,M*g)])]
def blocks2(D,al):
    md=env('MD','min1')
    yield from signblocks(md)
    yield from gram(D,al,env('MODES','TBSR'),md)
    yield from capblocks(md)
def solve(D):
    V=Q(env("VIS",".79313"))
    P=sdp.wt.info(blocks2(D,(1-V)/3))
    solver.solve([P],int(env('IT',40)),float(env('TOL',2.e-8)))
if __name__=="__main__":solve(int(sys.argv[1]))
