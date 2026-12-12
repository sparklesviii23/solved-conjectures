"""Contraction with the vanishing residual determinant on at most five contacts."""
import spherical
from spherical import *
from fit import *
import fit,solver
from itertools import product
def scheme(K=2):
    # exponents in X-Y, X-Z, Y-Z, and one real cycle. Matrix words start/end away from cost.
    for e in [ZERO,U,V]:
        for a,b,c in product(range(K+1),repeat=3):
            for d in [0,1]:
                if 2*(a+b+c)+3*d>2*K+1:continue
                for m,wrd in enumerate([(),(1,),(2,),(1,2),(1,0,2)]):
                    if e!=V and (a,b,m)>(b,a,[0,2,1,3,4][m]):continue
                    yield e,a,b,c,d,wrd
def terms():
    yield ZERO,one*27
    for e in [U,V,W]:yield e,one*(-9)
    for i,j in [(0,1),(0,2),(1,2)]:
        yield add([U,V,W][i],[U,V,W][j]),(one-G[i,j]*G[j,i])*3
    yield UVW,-det
def zeroes(K):
    for e,a,b,c,d,wrd in scheme(K):
        T=one
        for n,i,j in [(a,0,1),(b,0,2),(c,1,2)]:
            for _ in range(n):T=T*G[i,j]*G[j,i]
        if d:T=T*herm(0,1,2).tr()
        M=(I if not wrd else [X,Y,Z][wrd[0]] if len(wrd)==1 else herm(*wrd))*T
        yield writefields(fields((add(e,u),0,M*f) for u,f in terms()))
def setup():
    assert N<=5
    engine=spherical.setup()
    old=quartic.gram
    def new(*args):
        for j,h in enumerate(zeroes(int(os.getenv('DETFREE',2)))):yield ('det',j),0,[h]
        yield from old(*args)
    quartic.gram=new
    return engine
if __name__=="__main__":
    eng=setup()
    d=int(os.getenv("FOUR",4))
    if len(sys.argv)>1:
        v=float(sys.argv[1])
        a,b,c=map(int,sys.argv[2:5] or (12,10,6))
        if d:eng.fit(d,0,v,.4,a,b,c)
        else:
            prep=[U4,U3,U3V,U2V2]
            for f in prep:
                if f not in E:E.append(f)
            P=wt.info(quartic.gram(2,0,(1-v)/3,.4,a,b,c,2))
            solver.solve([P],int(os.getenv('IT',60)),float(os.getenv('TOL',2.e-7)))
    else:
        for f in [U4,U3,U3V,U2V2]:
            if f not in E:E.append(f)
        print([len(list(zeroes(j))) for j in (0,1,2)])
