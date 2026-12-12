"""Pure-cost pair constraints at 0.79313 with endpoint and overlap cuts."""
from pure import *
XMAX=Q(os.getenv("CAPX",".638"))
def card(k,i):return tuple(k*int(t==i) for t in range(N))
def label3(v,md,i,j,h,w,al,sp):
    y={}
    for c,t in words(h):
        u=unit(change(t,slot(v)))
        for r,q in w:push(y,emit(md,v[i],v[j],u,q,al,sp),r*c)
    return y
def ranges(a,al):
    for v in [(0,1,F),(0,1,2)]:
        sp=F in v
        U,V=card(1,0),card(1,1)
        for e,h in [((0,0,0),(0,1,2)),((1,0,0),(0,1,2)),((0,1,0),(0,1,2)),((1,1,0),(0,1,2))]:
            if not sp and e[0] and e[1]:continue
            u0=place(v,e)
            for md,i,j in m.orbits(h):
                if md not in os.getenv('MODES','TBSR'):continue
                for bi,n,ops in sdp.wt.raw(a,md=='R'):
                    w=[(3,u0),(-1,m.add(u0,U))]
                    yield ("scale",v,e,md,i,j,bi),n,[label3(v,md,i,j,H,w,al,sp) for H in ops]
                    if sp:
                        P=XMAX-m.G[0,2]*m.G[2,0]
                        yield ("overlap",v,e,md,i,j,bi),n,[label3(v,md,i,j,H*P,[(1,u0)],al,sp) for H in ops]
def traces(d,al):
    # If the total ordinary weight lies between l and h, both sides apply at any positive scalar.
    lo,hi=Q(os.getenv("LO",4.7)),Q(os.getenv("HI",9))
    for k in range(d):
        for j in range(2):
            for i in [F,0,1]:
                y=card(j,0)
                for G in [m.xx, m.G[0,2]*m.G[2,0]]:
                    v=(0,1,F)
                    z=m.one
                    for a in range(k):z=z*G
                    for sg,x in [(-1,hi),(1,lo)]:
                        if not x:continue
                        w=[(-sg*x,y)]+[(sg,m.add(y,card(1,t))) for t in range(M)]
                        def form(H):return label3(v,'S',v.index(i),0,H,w,al,True)
                        for u in (m.I,m.X,m.Y,m.Z):
                            yield ('range',i,j,k,sg),1,[form(u*z)]
def onface(k,d):
    for j in range(k+1):
        for l in range(k-j+1):
            P=m.one
            for _ in range(l):P=P*(m.G[0,2]*m.G[2,0])
            for _ in range(j):P=P*m.xx
            for _ in range(k-j-l):P=P*(m.G[1,2]*m.G[2,1])
            yield P
def capacity(al,deg):
    # Matrix terms V (3I - sum uX) V* with charged vector words collapsed.
    for i in [F,0,1]:
        v=(0,1,F)
        for z in [0,1]:
            e=(1,z,0)
            for j,g in enumerate(onface(deg,0)):
                for j0,H in enumerate([m.X,m.Y,m.I-m.Z]):
                    yield ("C",i,e,j,j0),1,[caprow(H*g,v,e,i)]
def sums(a,b,c,al):
    yield from sequence(a,b,c,al)
    if os.getenv("D"):yield from ranges(int(os.getenv('D')),al)
    if os.getenv("TR"):yield from traces(int(os.getenv("TR")),al)
    if os.getenv("CH"):yield from capacity(al,int(os.getenv("CH")))
def main(a,b,c):
    al=(1-Q(os.getenv("VIS",".79313")))/3
    P=sdp.wt.info(sums(a,b,c,al))
    solver.solve([P],int(os.getenv('IT',45)),float(os.getenv('TOL',2.e-8)))
if __name__=='__main__':main(*map(int,sys.argv[1:4]))
