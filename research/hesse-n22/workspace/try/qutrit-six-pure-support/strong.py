from tensor import *
import tensor
basic=tensor.directions
aux=tensor.auxiliary
def boost(d,a):
    yield from basic(d,a)
    xi=Q(env("XI",".637415"))
    for mode,i,j in orbits(c):
        if mode not in env("MODES","TBS"):continue
        for ib,(sz,ms) in enumerate(atable(int(env("KDEG",8)),mode=='R')):
            for t,p in enumerate([xi-x,xi-y]):
                cols=[]
                for M in ms:
                    u,v=apply2(mode,i,j,M*p,a)
                    cols.append({**{(0,*k):t for k,t in u.items()},**{(1,*k):t for k,t in v.items()}})
                yield ('rad',mode,i,j,ib,t),sz,cols
def cut(alpha):
    yield from aux(alpha)
    # D_{res} = det after compressing all remaining terms to the pure line
    # and tracing the plane. Cauchy after projecting off the pure ray.
    s=Q(env('S','3'))
    xi=Q(env("XI",".637415"))
    tri=herm(0,1,2).tr()
    polys=[
        [(O,(s-1)*one),(U,(2-s)*x-1),(V,(2-s)*y-1),(mul(U,V),x+y-tri)],
        [(O,(xi*s-1)*one),(U,x-xi),(V,y-xi)],
        [(O,Q(-3868,10000)*one),(U,one),(V,one)]]
    if int(env('CUT',4)):yield from geom(int(env('CUT',4)),alpha,env("LOCAL","TBSR"),polys)
def run(d):
    vis=Q(env("VIS",".79313"))
    tensor.directions=boost
    tensor.auxiliary=cut
    info=setup(d,(1-vis)/3)
    solver.solve([info],int(env("IT",70)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
