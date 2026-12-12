from capac import *

def pairs():
    xy=x*y
    tri=herm(0,1,2).tr()
    m=xx-tri+xy
    g=(1-x)*(1-y)
    t=tri*Q(1,2)-xy
    z=x*(1-x)
    # real reproducing kernels on a complex two-plane, including the radial factor
    yield one,one,2
    yield 2*m-g,(1-x)*(1-x),1
    yield 6*m*(m-g)+g*g,(1-x)*(1-x)*(1-x)*(1-x),0
    yield t,z,1
    yield (3*m-2*g)*t,z*(1-x)*(1-x),0
    yield 2*t*t-xy*m,z*z,0

def extra():
    for idx,(K,L,n) in enumerate(pairs()):
        basis=[(u,a,b) for u in [O,U] for a,b in [(one,one),(x,y),(x*x,y*y)][:n+1]]
        cols=[]
        for i,(u,f,_) in enumerate(basis):
            for j,(v,h,g) in enumerate(basis[:i+1]):
                r=orient(2,[(mul(u,flip(v)),I*(f*g*K)),(mul(u,v),I*(f*h*L*Q(1,4)))])
                if i!=j:r={k:b*2 for k,b in r.items()}
                cols.append(r)
        yield ('harm',idx),len(basis),cols
def blocks4(D,al):
    yield from blocks3(D,al)
    yield from extra()
if __name__=="__main__":
    V=Q(env("VIS",".79313"))
    P=sdp.wt.info(blocks4(int(sys.argv[1]),(1-V)/3))
    solver.solve([P],int(env('IT',48)),float(env('TOL',2.e-8)))
