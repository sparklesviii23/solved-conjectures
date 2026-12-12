"""Standard-library verification with principal minors and conditional matrix squares."""
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path[:0]=[str(HERE.parent/d) for d in ('qutrit-four-gram','qutrit-four-minors')]
from verifyq import *
import verifyq as vq
import minors
def minor_lists(d):
    for kind in 'TBS':
        for sub,fac in minors.factors(kind,(2,3)):
            # Use principal submatrices of the Gram matrix.
            assert len(sub) in (2,3) and len(set(sub))==len(sub) and set(sub)<=set(four.V4)
            assert fac==tuple(four.detterms(sub,sub))
            for k,gen in minors.extra(kind,d,sub,1):
                yield kind,k,sub,gen
def kernel_lists(d):
    for mode in 'SBR':
        for k in (['sca'] if mode=='R' else ['col','nor','sca']):
            for group4 in four.generator(k,d,2):
                kept=[]
                for a,x in group4:
                    if 3 in a or any(3 in divmod(h,4) for h in x):continue
                    t=four.charge(x)[2]+(2 in a)*(1 if k=='col' else -1)
                    if t not in (0,1):continue
                    if kept:assert t==e
                    e=t
                    kept.append((a,x))
                if kept:yield mode,k,e,kept
def plain(data):
    d,inc,alpha,lo,hi=config(data)
    assert d==4 and inc==0 and data['binary']==4
    return d,alpha,lo,hi
def cmds(data,key,lists):
    assert all(type(u) is int for u in data[key])
    it=iter(data[key])
    for kind,k,p,gen in lists:
        M=read_matrix(it,len(gen))
        for i,v in enumerate(gen):
            for j,w in enumerate(gen[:i+1]):
                r=M[i][j]*(1+(i!=j))
                if r:yield kind,k,p,v,w,r
    assert next(it,None) is None
def lift(w):
    a,x=w
    def ix(j):
        assert j in (0,1,2)
        return 3 if j==2 else j
    return tuple(map(ix,a)),four.edge(4*ix(h//4)+ix(h%4) for h in x)
def contributions(data):
    d,alpha,lo,hi=plain(data)
    C={}
    for mode,k,sub,v,w,r in cmds(data,'minor',minor_lists(d)):
        for t,x in four.detterms(sub,sub):
            for s,(i,j,y) in four.pair(k,v,w):
                four.emit(C,mode,four.mon(i,j,x+y),r*t*s,alpha,lo,hi)
    # Condition on slots 0 and 1. Off diagonal uses 2 and 3. Diagonal uses 2 only.
    D={}
    for mode,k,e,v,w,r in cmds(data,'kernel',kernel_lists(d)):
        c=F(-1,3) if e else 1
        for s,(i,j,x) in four.pair(k,v,lift(w)):
            g=four.mon(i,j,x+((11,) if e else ()))
            four.occurs(g)
            four.emit(C,mode,g,s*r*c,alpha,lo,hi)
        for s,g in four.pair(k,v,w):
            assert four.occurs(g)[3]==0
            four.push(D,(mode,(1,1,2),g),r*s*c)
            if e:four.push(D,(mode,(1,1,1),g),r*s)
    return C,D
def add_diag(C,D,alpha):
    ratio={(a,b):alpha/(1-2*alpha) for a in base for b in base}
    for (mode,e,g),r in D.items():
        H=collapse.convert(g,(0,1,2))*r
        for ep,p in perms3(e):
            apply(C[ep][0],(0,1,2),mode,p[0],p[1],H.perm(p),ratio,alpha)
def reads(data):
    d,al,lo,hi=plain(data)
    for k,a,b,x,z,r in data['transfer']:
        assert k==0 and type(x) is list and all(type(q) is int for q in [k,a,b,z,r]+x)
        assert a==b==-1 or a in (1,2,3) and b in (1,2,3)
        assert len(x)<=10 and all(i in four.ED for i in x)
        key=(k,a,b,tuple(x))
        assert key==four.canon(k,key[1:]) and z in four.usable(key,0)
        yield key,z,r
def netk(data,detail=False):
    d,alpha,lo,hi=plain(data)
    C,D=contributions(data)
    for key,r in first(data).items():four.push(C,key,r)
    baseC=base3(data)
    for key,z,r in reads(data):
        four.push(C,key,r)
        for e,j,H in collapse.contract(key,z):addop(baseC,e,j,H*(-r))
    add_diag(baseC,D,alpha)
    scale=data['scale'];assert type(scale) is int and scale>0
    e=[F(0) for _ in range(3)]
    for key,s in C.items():
        assert type(s) in (F,int)
        e[key[0]]+=abs(s)
    h=2*e[1]+F(2,9)*e[2]
    loss4=9*8*7*6*F(9,8)**3*(e[0]+h)/scale
    orig=verify3.base3
    try:
        verify3.base3=lambda x:baseC
        rem=err3(data,detail)
    finally:verify3.base3=orig
    if detail:print('raw',float(F(84*data['z'][-1],scale)),'post-triple',float(rem),'four-errors',[float(x/scale) for x in e],'four-charge',float(loss4),flush=True)
    return rem-loss4
def checkk(data):
    v=F(data['v']);y=netk(data,True)
    print('v',v,'unrestricted','net',y,'decimal',float(y),flush=True)
    assert y>0
if __name__=='__main__':checkk(load(sys.argv[1]))
