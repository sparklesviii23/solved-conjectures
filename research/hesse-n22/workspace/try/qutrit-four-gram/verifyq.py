"""Standard-library verification of the four-label test and its triple image."""
from pathlib import Path
import sys,os
ROOT=Path(__file__).resolve().parent
sys.path[:0]=[str(ROOT),str(ROOT.parent/'qutrit-weight-four'),str(ROOT.parent/'qutrit-mean-fields')]
from verify_extra import *
import four,split,collapse
def config(data):
    v,alpha,D,inc,a,b,c,k,m=params(data)
    d=data['four'];b4=data['binary']
    assert type(d) is int and type(b4) is int and 2<=b4<=d<=4
    os.environ['B4']=str(b4)
    h=F(data.get('hi',data['lo']));assert m<=h<=1
    verify3.generate=generate_extra if inc else generate4
    return d,inc,alpha,m,h*(1/alpha-2)
def first(data):
    d,inc,alpha,lo,hi=config(data)
    C={}
    zz=data['zero']
    assert all(type(u) is int for u in zz)
    for z,col in zip(zz,four.zeroes(2*d+1,inc),strict=True):
        for h,s in col.items():four.push(C,h,z*s)
    p=data['gram4']
    assert all(type(u) is int for u in p)
    it=iter(p)
    for kind,k,gen in split.pieces(d,inc):
        M=read_matrix(it,len(gen))
        for a,b1 in enumerate(gen):
            for j,b2 in enumerate(gen[:a+1]):
                r=M[a][j]*(1+(a!=j))
                if not r:continue
                for s,t in b1:
                    for w,y in b2:
                        for f,z in four.pair(k,t,y):
                            four.emit(C,kind,z,r*s*w*f,alpha,lo,hi)
    assert next(it,None) is None
    return C
def read_terms(data):
    d,inc,alpha,lo,hi=config(data)
    for item in data['transfer']:
        k,a,b,x,z,r=item
        assert type(x) is list and all(type(q) is int for q in [k,a,b,z,r]+x)
        assert k in (0,3) and (k==0 or inc and a==b==-1)
        assert a==b==-1 or a in four.V4 and b in four.V4 and (k!=0 or a*b!=0)
        assert len(x)<=2*d+1 and all(i in four.ED for i in x)
        key=(k,a,b,tuple(x))
        assert key==four.canon(k,key[1:]) and z in four.usable(key,inc)
        yield key,z,r
def augmented(data):
    C=base3(data)
    for key,z,r in read_terms(data):
        for e,j,H in collapse.contract(key,z):addop(C,e,j,H*(-r))
    return C
verify3.base3=augmented
def net(data,detail=False):
    C=first(data)
    for key,z,r in read_terms(data):four.push(C,key,r)
    scale=data['scale'];assert type(scale) is int and scale>0
    e=[F(0) for _ in range(4)]
    for key,s in C.items():
        assert type(s) in (F,int)
        e[key[0]]+=abs(s)
    h=2*e[1]+F(2,9)*e[2]
    # ordered distinct quartets, using the remaining 8 weights for the last three
    factor=9*8*7*6*F(9,8)**3
    loss4=(factor*(e[0]+h)+9*8*7*6*e[3])/scale
    rem=err3(data,detail)
    if detail:print('raw',float(F(84*data['z'][-1],scale)),'post-triple',float(rem),'four-errors',[float(x/scale) for x in e],'four-charge',float(loss4),flush=True)
    return rem-loss4
def check(data):
    y=net(data,True)
    print('v',F(data['v']),'trace interval',data['lo'] if data['dims'][1] else 'unrestricted','net',y,'decimal',float(y),flush=True)
    assert y>0
if __name__=='__main__':check(load(sys.argv[1]))
