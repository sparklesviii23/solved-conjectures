from hprice import *
import cost_kernel as ck
def limited(al):
    # m is the least price among all six, including the pure price 1.
    lo,hi=Q(env("PRICE")),Q(env("PMAX"))
    R=1/al-2
    assert 0<lo<hi<=1 and not env('SLO')
    th=Q(env("S"))
    m=min(hi*R*th,((1-al*(3-4*al))*th-1)/(al*(1-al)))
    os.environ["SBOUND"]=str(m)
    yield from withh(al)
    ends=[mul(r,t) for r in (U,sub(O,U)) for t in (V,sub(O,V))]
    for j,(n,L) in enumerate(atable(int(env("PRD",6)),True)):
        for t,sg in [(lo,1),(hi*R,-1)]:
            for w in ends:
                cols=[]
                for A in L:
                    R0=orient(0,[(w,A*sg)])
                    push(R0,orient(2,[(w,A*(-sg*t))]))
                    cols.append(R0)
                yield ('price',j),n,cols
def run(d):
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=limited
    info=setup(d,(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
