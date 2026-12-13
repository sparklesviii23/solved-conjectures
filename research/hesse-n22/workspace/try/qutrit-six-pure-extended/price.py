from cost_kernel import *
import cost_kernel as ck

def cutcost(al):
    yield from ck.joint(al)
    lower=Q(env("SLO",0))
    upper=Q(env("SBOUND",40))
    for t,sg in [(lower,1),(upper,-1)]:
        yield ('price',t),1,[push(orient(0,[(U,I*(one*(sg*5)))]),orient(2,[(O,I*(one*(-sg*t)))]))]
    # sum u_i <A_i,Z> unrestricted price concentration
    if env("ZLO"):
        for t,sg in [(Q(env("ZLO")),1),(Q(env("ZHI")),-1)]:
            yield ('zprice',t),1,[push(orient(0,[(U,Z*(one*(sg*5)))]),orient(2,[(O,I*(one*(-sg*t)))]))]
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=cutcost
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",75)),float(env('TOL',2.e-8)))
