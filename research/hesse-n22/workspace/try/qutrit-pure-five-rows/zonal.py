"""Conditional harmonics centered on a pure cost. Five other labels."""
from five import *
def kernels():
    r=herm(0,1,2).tr()*Q(1,2)
    u=xx+x*y-2*r
    d=(1-x)*(1-y)-u
    t=r-x*y
    for H,h in ((one,one),(t,x*(1-x)),(u-d,(1-x)*(1-x)),
              (2*t*t-x*y*u,x*x*(1-x)*(1-x)),(t*(u-2*d),x*(1-x)*(1-x)*(1-x)),
              (u*u-4*u*d+d*d,(1-x)*(1-x)*(1-x)*(1-x))):
        yield H,h
def zonal():
    n=int(env("RAD",2))
    inc=int(env("WEIGHT",1))+1
    def rad(a,i):
        r=one
        for _ in range(i):r=r*a
        return r
    for j,(K,d) in enumerate(kernels()):
        g=[(a,b) for a in range(inc) for b in range(1+max(0,n-(j>=3)))]
        cols=[]
        for i,(u,l) in enumerate(g):
            for h,(v,k) in enumerate(g[:i+1]):
                mul0=1+int(i!=h)
                col=orient(2,[(wt((u,v)),I*(rad(x,l)*rad(y,k)*K*mul0)),
                   (wt((u+v,0)),I*(rad(x,l+k)*d*Q(mul0,other)))])
                cols.append(col)
        yield ('harm',j),len(g),cols
def moments():
    if not env('S') or env('LO',env("S"))!=env("S"):return
    s=Q(env("S"));b=3-s
    def shape(w):
        return orient(2,[(mul(U,U),I),(mul(U,V),I*(xx*other)),(O,I*(-w/Q(other+1)))])
    if env('PURITY'):
        yield ('shape',),0,[shape(3-2*b+Q(env('PURITY')))]
    else:
        yield ('lshape',),1,[shape(3-2*b+b*b/2)]
        yield ('ushape',),1,[{k:-t for k,t in shape(3-2*b+min(b*b,b)).items()}]
def data(D,a):
    items=list(moments())
    yield from (q for q in items if q[1]==0)
    yield from blocks3(D,a)
    yield from (q for q in items if q[1]>0)
    yield from zonal()
def runz(D):
    V=Q(env("VIS",".79313"))
    P=sdp.wt.info(data(D,(1-V)/3))
    solver.solve([P],int(env('IT',38)),float(env('TOL',2.e-8)))
if __name__=="__main__":runz(int(sys.argv[1]))
