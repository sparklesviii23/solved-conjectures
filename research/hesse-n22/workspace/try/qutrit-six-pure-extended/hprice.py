from hankel import *
def localtests(a):
    # The binary differences with two possible repeated labels. Apply on span(z,Xz).
    for i,j in [(0,2),(2,0)]:
        for location in range(2):
            cols=[[Z,herm(0,2),X*x],[X,herm(0,2),Z*x]][location]
            yield ('bin',i,j),[[ (i,I*(N.tr()*(1-2*a))-N),(j,N-I*(N.tr()*a)) ] for N in cols]
        yield ('binary',i,j),[[(i,I*(1-2*a)-X),(j,X-I*a)]]
    mi=Q(env("PRICE","0"))
    lo=max(1/(1/a-2),mi)
    hi=(1/a-2)*Q(env('PMAX','1'))
    for t,b in [(lo,1),(hi,-1)]:yield ('trace',),[[(0,I*b),(2,I*(-b*t))]]
    yield ('trace',),[[(0,I*(1-x)-Z)]]
def addh(a):
    h=[(O,one),(U,one*(-1)),(V,xx*(-4))]
    g=[(O,(1-x)*3-one),(U,x),(V,(x+xx-1)*4)]
    assert Q(env("LO"))>2
    # E(h)=<B,X>, E(g)=(3-s)(1-x)-<B,X>.
    factors=[h,g]
    if env("PRICE"):factors+=[[(O,one)]]
    for q,r in localtests(a):
        for F in factors:
            for w in [U,sub(O,U)]:
                for p in powers(2):
                    cols=[]
                    for L in r:
                        d={}
                        for j,N in L:push(d,orient(j,[(mul(w,m),N*(p*k)) for m,k in F]))
                        cols.append(d)
                    yield q,2 if len(cols)>1 else 1,cols
def withh(a):
    yield from joint2(a)
    yield from addh(a)
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=withh
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
