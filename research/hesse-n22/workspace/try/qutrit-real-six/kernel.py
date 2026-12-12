from real import *
from math import comb
# Legendre kernels P_l(cos) PSD on the real unit sphere. Values at equality are 1.
leg=[{0:1},{1:1}]
for l in range(1,9):
    q={}
    for p,w in leg[-1].items():push(q,{p+1:w},Q(2*l+1,l+1))
    push(q,leg[-2],Q(-l,l+1))
    assert sum(q.values())==1
    leg.append(q)
def partner(t):
    a,x=t
    return tuple(i if i!=2 else 3 for i in a),tuple((i if i!=2 else 3,j if j!=2 else 3) for i,j in x)
def kernel_list(q):
    for l in range(min(2*q+1,int(env('SPIN',6))+1)):
        for mode in env("MODESK","SBR"):
            for typ in ((0,) if mode=='R' else (0,1,2)):
                h=q-(l+1)//2-int(typ==2)
                if h<0:continue
                groups=defaultdict(list)
                for x,m in powers(3,h):
                    for a in choose(range(3),typ):
                        key=m^mask(a)
                        if (key>>2)!=(l%2):continue
                        if mode=='S' and a==(0,):continue
                        groups[key].append((a,x))
                for g in groups.values():
                    if len(g)>=int(env("KMIN",1)):yield mode,l,g
def kernels(q):
    for mode,l,g in kernel_list(q):
        cols=[]
        for a,(r,x) in enumerate(g):
            for b,d in enumerate(g[:a+1]):
                C={}
                for h,(i,j,y) in matrix(r,d[0]):
                    push(C,op(mode,word(i,j,x+d[1]+y),(1,1,2,0,0,0)),Q(h*(1+int(a!=b)),3))
                c,v=partner(d)
                for h,(i,j,y) in matrix(r,c):
                    for p,w in leg[l].items():
                        G=word(i,j,x+v+y+((2,3),)*p)
                        push(C,op(mode,G,W4),w*h*(1+int(a!=b)))
                cols.append(C)
        yield ('kernel',mode,l),len(g),cols
def capacities(d):
    # trace M * (2I - u0 X - u1 Y - u2 Z) paired with a positive trace.
    # Includes analogous nonnegative projections at one or two nodes.
    for md,sb,g in families(3,d):
        if md!='T' or sb:continue
        for e,w in multipliers(3,'T'):
            if max(e)>1:continue
            cols=[]
            for a,(r,x) in enumerate(g):
                for b,(c,y) in enumerate(g[:a+1]):
                    C={}
                    for h,(i,j,z) in matrix(r,c):
                        for f,l in w.items():
                            m=x+y+z
                            v=word(-1,-1,m+(((i,j),) if i>=0 else ()))
                            push(C,red(0,f,v),(6 if i<0 else 2)*l*h*(1+int(a!=b)))
                            for u in range(3):
                                b1=list(f);b1[u]+=1
                                v=word(-1,-1,m+(((i,u),(j,u)) if i>=0 else ()))
                                push(C,red(0,tuple(b1),v),-l*h*(1+int(a!=b)))
                    cols.append(C)
            yield ('capacity',e),len(g),cols
def extended(q,d):
    yield from blocks(q,d)
    yield from kernels(q)
    if env('CAP'):yield from capacities(int(env("CAP")))
def run(q,d):
    P=sdp.wt.info(extended(q,d))
    solver.solve([P],int(env('IT',48)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(*map(int,sys.argv[1:]))
