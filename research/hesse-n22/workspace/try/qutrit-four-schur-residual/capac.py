from pairweight import *
from fractions import Fraction as Q
def geom(D,al,types,polys):
    for mode,i,j in orbits(c):
        if mode not in types:continue
        for ib,(sz,ms) in enumerate(atable(D,mode=='R')):
            for pn,expr in enumerate(polys):
                cols=[]
                for M in ms:
                    d={}
                    for poly,g in expr:combine(d,apply2(mode,i,j,M*g,al),poly)
                    cols.append(d)
                yield (mode,i,j,ib,pn),sz,cols
def low(D,al,md):
    polys=[[(mul(sub(O,U),sub(O,V)),one),(mul(U,V),0-xx)],
           [(O,one),(U,0-x),(V,0-y)],
           [(U,Q(os.getenv("XI",".641905"))-x)],[(mul(U,V),Q(os.getenv("XI",".641905"))-x)],
           [(U,1-xx),(mul(U,V),0-xx+xx*xx)]]
    # last is u(1-r)(1-vr)
    if env("S"):
        s=Q(env("S"));lo=Q(env("LO",env("S")))
        if s<2:polys.append([(O,s*one),(U,0-one),(V,0-one)])
        if lo>1:polys.append([(O,(1-lo)*one),(U,one),(V,one)])
    tri0=herm(0,1,2).tr()
    for b0,sg in [(s,1),(lo,-1)]:
        poles=[(O,(b0-1)*one),(U,(2-b0)*x-1),(V,(2-b0)*y-1),(mul(U,V),x+y-tri0)]
        polys.append([(w,p*sg) for w,p in poles])
    yield from geom(D,al,env('LOCAL','SBTR'),polys)
def ids(md):
    if not env('S'):return
    s=Q(env('S'));mn=Q(env('LO',env("S")))
    for g in powers(RNG):
        for i,N in [(0,I),(0,Z),(0,I-Z),(2,I)]:
            for w in ([O,U] if md!='min1' else [O]):
                if s==mn:
                    yield ('tot',i),0,[orient(i,[(w,N*g*s),(mul(w,U),N*g*(-1)),(mul(w,V),N*g*(-2))])]
                else:
                    for L,sgn in [(s,1),(mn,-1)]:
                        yield ('tot',i),1,[orient(i,[(w,N*g*(sgn*L)),(mul(w,U),N*g*(-sgn)),(mul(w,V),N*g*(-2*sgn))])]
def more(md):
    # trace T residual lower + upper and B applied to span(F,P_i)
    s=Q(env("S",3));lo=Q(env("LO",env("S","1.56")))
    t=min(3-lo,1)
    for g in powers(RNG):
        for w in ([O] if md=='min1' else [O,U,sub(O,U)]):
            for i,N in [(0,I),(0,Z),(0,I-Z),(2,I)]:
                # h=1-u-2vr, h<=t(1-x), h>=(2-S)(1-x)
                for L,sgn in [(t,1),(max(0,2-s),-1)]:
                    if not L:continue
                    yield ('trr',i),1,[orient(i,[(w,N*g*(L*(1-x)-1)*sgn),(mul(w,U),N*g*sgn),(mul(w,V),N*g*xx*(2*sgn))])]
            # B bounded by t(I-Z)
            yield ('lower',),1,[orient(0,[(w,((I-Z)*t-I)*g),(mul(w,U),X*g),(mul(w,V),Y*g*2)])]
def capop():
    # I-uX-vY>=0 and 1-u x-v y>=0
    for g in powers(max(1,RNG-1)):
        for i,M in [(0,I),(0,Y),(0,Z),(2,I)]:
            yield ('capop',i),1,[orient(i,[(O,M*g),(U,M*g*(0-x)),(V,M*g*(0-y))])]
        yield ('ct',),1,[orient(0,[(O,I*g),(V,Y*g*(-1))])]
def blocks3(D,al):
    md=env('MD','min1')
    if env('S') and env('LO',env('S'))==env('S'):yield from ids(md)
    yield from signblocks(md)
    yield from gram(D,al,env('MODES','TBSR'),md)
    yield from capblocks(md)
    if env('S') and env('LO',env('S'))!=env('S'):yield from ids(md)
    yield from more(md)
    yield from capop()
    if int(env('LOC','6')):yield from low(int(env('LOC','6')),al,md)
def context(D):
    V=Q(env("VIS",".79313"))
    P=sdp.wt.info(blocks3(D,(1-V)/3))
    solver.solve([P],int(env('IT',38)),float(env('TOL',2.e-8)))
if __name__=="__main__":context(int(sys.argv[1]))
