from harmonic import *
def single(d,alpha):
    # one higher degree with a common product weight
    for mode,i,j in orbits(c):
        if mode not in env('PLUS','TBS'):continue
        for bi,(sz,ms) in enumerate(atable(d,mode=='R')):
            cols=[]
            for M in ms:
                r={}
                combine(r,apply2(mode,i,j,M,alpha),mul(U,V))
                cols.append(r)
            yield ('boost',mode,i,j,bi),sz,cols
def direct(D,a):
    yield from blocks4(8,a)
    yield from single(D,a)

if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    info=sdp.wt.info(direct(int(sys.argv[1]),(1-vis)/3))
    solver.solve([info],int(env('IT',48)),float(env('TOL',2.e-8)))
