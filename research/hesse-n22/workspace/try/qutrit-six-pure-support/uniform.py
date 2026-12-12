from harmonic import *
def isot(D,al):
    u=Q(env("A",".48"))
    os.environ['OTH']=str(4*u)
    yield from equal(D,al)
    for i,(K,L,n) in enumerate(pairs()):
        basis=[(one,one),(x,y),(x*x,y*y)][:n+1]
        cols=[]
        for a,(f,_) in enumerate(basis):
            for b,(h,g) in enumerate(basis[:a+1]):
                cols.append(signcol(2,I*(f*(g*K+h*L*Q(1,4))*(2 if a!=b else 1))))
        yield ('harm',i),len(basis),cols
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    info=sdp.wt.info(isot(int(sys.argv[1]),(1-vis)/3))
    solver.solve([info],int(env('IT',48)),float(env('TOL',2.e-8)))
