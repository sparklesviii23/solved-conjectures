"""Nonnegative local multipliers from principal minors of the complementary Gram."""
import window
from window import *
from itertools import product
def free2():
    yield ZERO,one*9
    yield U,one*(-3)
    yield V,one*(-3)
    yield UV,one-xx
def free3():
    yield ZERO,one*27
    for v in (U,V,W):yield v,one*(-9)
    for k,j in [(0,1),(1,2),(2,0)]:
        yield add([U,V,W][k],[U,V,W][j]),(one-G[k,j]*G[j,k])*3
    yield UVW,det*(-1)
def extra(H,t,alpha,axes,name,degree):
    modes=os.getenv('MODES','TBSR')
    for mode,i,j in orbits(axes):
        if mode not in modes:continue
        for bi,n,ops in sdp.wt.raw(degree,mode=='R'):
            cols=[]
            for M in ops:
                data={}
                for e,h in H:
                    for m,x in t:
                        for k,v in sdp.scatter(M*h,add(e,x),mode,i,j,alpha,None,0).items():
                            data[k]=data.get(k,0)+v*m
                cols.append(data)
            yield (name,mode,i,j,bi),n,cols
def specs():
    l,h=F(os.getenv('LO',1)),F(os.getenv('HI',2))
    t3=int(os.getenv('D3',4));t2=int(os.getenv('D2',4))
    if t3>0:
        if os.getenv('T3X','1')=='1':
            for j in (0,1):
                yield list(free3()),terms(((j,1-j),(0,0),(0,0)),l,h),(0,1,1),('det3',j),t3
        else:yield list(free3()),[(1,ZERO)],(0,0,0),('det3',-1),t3
    if t2>0:
        for i,j in product(range(2),repeat=2):
            yield list(free2()),terms(((i,1-i),(0,0),(j,1-j)),l,h),(0,1,2),('det2',i,j),t2
def local(d,inc,alpha,m,a,b,c,k=0):
    yield from window.proposal(d,inc,alpha,m,a,b,c,k)
    for H,t,axes,name,degree in specs():
        yield from extra(H,t,alpha,axes,name,degree)
def init():
    eng=window.setup()
    quartic.gram=local
    return eng
if __name__=='__main__':
    v,d,a,b=sys.argv[1:]
    init().fit(int(d),0,float(v),.4,int(a),int(b),0)
