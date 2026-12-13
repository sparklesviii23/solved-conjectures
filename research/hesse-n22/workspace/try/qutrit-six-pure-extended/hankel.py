from matrixcap import *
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
def pricemass():
    for lo,hi,M in [(env("SLO"),env("SBOUND"),I),(env("ZLO"),env("ZHI"),Z)]:
        if not lo or not hi:continue
        for a,b in [(Q(lo),1),(Q(hi),-1)]:
            for g in powers(RNG):
                for w in [O,U,sub(O,U)]:
                    # sum_i f_i sum_j u_j tr(A_j M). The self term is restored once.
                    R=orient(0,[(mul(U,w),M*(g*b)),(mul(U,flip(w)),M*(g.perm(flipxy)*(4*b)))])
                    push(R,orient(2,[(w,I*(g*(-b*a)))]))
                    yield ('mass',),1,[R]
def joint2(al):
    yield from (enhanced(al) if int(env("MATRIX",0)) else joint(al))
    yield from liftweights(int(env('HS',6)),env('TYPES','SBR'))
    yield from pricemass()
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=joint2
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
