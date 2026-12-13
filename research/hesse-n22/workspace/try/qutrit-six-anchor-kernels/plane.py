from algebra import *
import sdp,solver,os,time,sys
env=os.getenv
Q=F
flipxy=(1,0,2)
c=(0,0,1)
x=G[0,2]*G[2,0]
y=G[1,2]*G[2,1]
def ztr(M):
    return M.c+sum((m*G[2,i]*G[j,2] for (i,j),m in M.B.items()),P())
def expand0(T,S):
    A,B,C=T
    U=A+B+C-I*C.tr()
    for key,q in polynomials(U):
        for mon,z in q.items():yield (0,key,mon),z
    for i in [0,1]:
        for mon,z in (T[i].tr()-C.tr()).items():yield (1,i,mon),z
    for i in [0,1]:
        for key,q in polynomials(S[i],i):
            for mon,z in q.items():yield (2+i,key,mon),z
    for key,q in polynomials(S[2],2):
        for mon,z in q.items():yield (4,key,mon),z
def gramcols(D,al,types):
    ratio={(i,j):(1 if i==j==1 else al/(1-2*al)) for i in [0,1] for j in [0,1]}
    for mode,i,j in orbits(c):
        if mode not in types:continue
        for ib,(sz,ms) in enumerate(atable(D,mode=='R')):
            cols=[]
            for M in ms:
                out=blank()
                apply(out,c,mode,i,j,M,ratio,al)
                cols.append(dict(expand0(*out)))
            yield (mode,i,j,ib),sz,cols
def signcol(i,M):
    out=blank()
    for r in group(c):
        l=r[i]
        out[1][l]=out[1][l]+M.perm(r)
    return dict(expand0(*out))
def equal(D,al):
    n=4
    a=Q(env("A",".5"))
    b0=Q(env("OTH",str(3*a)))
    res=Bres=I-X*a-Y*b0
    hx=one-x*a-b0*y
    tri=herm(0,1,2).tr()*Q(1,2)
    hx2=(1-a)*x-b0*tri
    hz=Z*2-herm(0,2)*a-herm(1,2)*b0
    mom=[(0,M*g) for M in (I,Z) for g in (hx,hx2)]
    mom+=[(0,hz),(2,I*hx),(2,I*hx2)]
    b=one
    for l in range(1+int(env('RNG',3))):
        for i,M in mom:
            yield ('eq',l,i),0,[signcol(i,M*b)]
        b=b*(2*x-1)
    yield ('goal',),0,[signcol(2,I)]
    yield from gramcols(D,al,env("MODES","TBSR"))
    if env("RES","1")=="1":
        h=1-a-b0*xx
        hs=[(0,Bres),(0,I-Z-Bres),(0,I*h),(0,Z*h),(0,I*(one-x-h)),(0,Z*(one-x-h)),
            (2,I*h),(2,I*(one-x-h))]
        m=int(env("RNG",3))
        for l in range(m+1):
            b=one
            for j in range(m):b=b*(x if j<l else 1-x)
            for i,M in hs:
                yield ('capacity',l,i),1,[signcol(i,M*b)]
    if env("GAP","1")=="1":
        m=int(env("RNG",3))
        for l in range(m+1):
            b=one
            for j in range(m):b=b*(x if j<l else 1-x)
            b=b*(Q(os.getenv("XI",".641905"))-x)
            for i,M in [(0,I),(0,Z),(0,I-X-Z+herm(0,2)-X*x),(2,I)]:
                yield ('gap',l,i),1,[signcol(i,M*b)]
def run(D):
    v=Q(env("VIS",".79313"))
    P=sdp.wt.info(equal(D,(1-v)/3))
    solver.solve([P],int(env('IT',45)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
