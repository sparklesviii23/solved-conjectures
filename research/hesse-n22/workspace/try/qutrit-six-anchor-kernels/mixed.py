from average import *
def liftweights(d,modes):
    al=(1-Q(env("VIS",".79313")))/3
    for mode,i,j in orbits(c):
        if mode not in modes:continue
        for k,(sz,ms) in enumerate(atable(d,mode=='R')):
            a=[apply2(mode,i,j,M,al) for M in ms]
            for w in [[O,U,V,mul(U,V)][:int(env("NUM",4))]]:
                cols=[]
                for l in range(sz*len(w)):
                    b,t=divmod(l,sz)
                    for h in range(l+1):
                        z,r=divmod(h,sz)
                        pos=max(t,r)*(max(t,r)+1)//2+min(t,r)
                        ww=mul(w[b],w[z])
                        if b!=z and r==t:ww={k:2*u for k,u in ww.items()}
                        R={}
                        combine(R,a[pos],ww)
                        cols.append(R)
                yield ("moment",mode,i,j,k),sz*len(w),cols
def stronger(al):
    yield from mixed(al)
    yield from liftweights(int(env('HS',6)),env('TYPES','SBRT'))
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=stronger
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
