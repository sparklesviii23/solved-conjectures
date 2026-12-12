"""Fixed largest anchor, physical weights. Numerical search only."""
import pairweight as pw
from capac import *
from fractions import Fraction as Q
a=Q(env("A",".7"));n=int(env("N",6));other=n-2
lower=max(Q(0),min(3-(n-1)*a,a-Q(1,20)))
def expand(T,S):
    A,B,C=T
    U=A+B+C-I*C.tr()
    for key,q in polynomials(U):
        for mon,z in q.items():yield (0,key,mon),z
    for i in [0,1]:
        for mon,z in (T[i].tr()-C.tr()).items():yield (1,i,mon),z
    for i in range(3):
        for key,q in polynomials(S[i],i):
            for mon,z in q.items():yield (2+i,key,mon),z
pw.expand0=expand
def customweights(md):
    u=sub(U,wt((0,0),lower));v=sub(V,wt((0,0),lower))
    s=sub(wt((0,0),a),U);t=sub(wt((0,0),a),V)
    if md=='min2':
        return [mul(i,j) for i in [mul(u,u),mul(u,s),mul(s,s)] for j in [mul(v,v),mul(v,t),mul(t,t)]]
    return [mul(i,j) for i in [u,s] for j in [v,t]]
pw.weights=customweights
def conditional():
    tri=herm(0,1,2).tr()*Q(1,2)
    L=[(3-a,one,one),(1-a*x,one,xx),(1-a,x,y),((1-a)*x,x,tri)]
    for i,M in [(0,I),(0,Z),(2,I),(2,X)]:
        for B,C,D in L:yield i,(M*B,M*C,M*D)
    for i in (0,2):
        yield i,(I-Z*a,X,Y)
    yield 0,(Z*(2*(1-a)),herm(0,2),herm(1,2))
    yield 2,(X*2-herm(0,2)*a,X*2,herm(0,1))
def free(md):
    for i,(B,C,D) in conditional():
        p=one
        for d in range(RNG+1):
            for w in ([O,U] if md=='min2' else [O]):
                yield ('zero',d,i),0,[orient(i,[(w,B*p),(mul(w,U),C*p*(-1)),(mul(w,V),D*p*(-other))])]
            p=p*(2*x-1)
    yield ('target',),0,[orient(2,[(O,I)])]
def cap(D,al):
    pair=[(mul(sub(O,U),sub(O,V)),one),(mul(U,V),0-xx)]
    xcut=[(sub(O,U),one*(1-a)),(U,0-x*a)]
    det3=[(O,(1-a)*one),(U,a-1-x*a),(V,a-1-y*a),(mul(U,V),1-xx-det*a)]
    # det(I-uX-vY-aZ) = 1-u-v-a+uv(1-r)+ua(1-x)+va(1-y)-uva detG
    sets=[pair,xcut,det3]
    for g in [V,sub(wt((0,0),a),V)]:
        sets.append([(mul(g,h),M) for h,M in xcut])
    yield from geom(D,al,'TBSR',sets)
def program(D,al):
    md=env('MD','min1')
    yield from free(md)
    yield from gram(D,al,'TBSR',md)
    if int(env('LOC','6')):yield from cap(int(env('LOC','6')),al)
def run(D):
    V=Q(env("VIS",".79313"))
    P=sdp.wt.info(program(D,(1-V)/3))
    solver.solve([P],int(env('IT',45)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
