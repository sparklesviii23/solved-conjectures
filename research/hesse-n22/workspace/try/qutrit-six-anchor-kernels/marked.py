from tensor import *
import tensor

def endpoints():
    return Q(env('A')),Q(env('B'))
def center():
    # W = I - uX -4vY - (3-u-4v)Z has conditional mean zero.
    coeff= [(O,None,1),(U,0,-1),(V,1,-4),(O,2,-3),(U,2,1),(V,2,4)]
    for i,op in [(0,I),(0,Z),(2,I),(2,X)]:
        for cyc in [(0,),(2,),(0,2)]:
            parts=[]
            for g,r,b in coeff:
                f=cyc if r is None else (*cyc,r)
                parts.append((g,op*(herm(*f).tr()*Q(b,2))))
            yield i,parts
    for i,tag in [(0,2),(2,0)]:
        for left in [(),(tag,),(tag,i)]:
            parts=[]
            for g,r,b in coeff:
                f=left if r is None else (*left,r)
                parts.append((g,(herm(*f)*Q(b,2)) if f else I*b))
            yield i,parts
def free():
    for i,T in center():
        t=one
        for k in range(RNG+1):
            for e in [O,U]:
                yield ('zero',k,i),0,[orient(i,[(mul(s,e),A*t) for s,A in T])]
            t=t*(2*x-1)
    yield ('goal',),0,[orient(2,[(O,I)])]
def capmark(al):
    # physical weights not exceeding a given maximum.
    a,b=endpoints()
    p=Q(env("MIN",".1295"))
    h=Q(env("MAX",str(b)))
    for g in powers(RNG):
        for i,N in [(0,I),(0,Z),(0,I-Z),(2,I),(2,X),(2,I-X)]:
            for t in (O,U,sub(O,U)):
                for L,sg in [(3-a,1),(3-b,-1)]:
                    yield ('band',),1,[orient(i,[(t,N*(L*sg*g)),(mul(t,U),N*(g*(-sg))),(mul(t,V),N*(g*(-4*sg)))])]
    # Principal minors for two ordinary labels, the distinguished ray, and all three.
    f=Q('.3868')
    base=[[(mul(sub(O,U),sub(O,V)),one),(mul(U,V),0-xx)],
          [(O,(1-a)*one),(U,(a-1)*one-a*x)],
          [(O,(1-a)*one),(U,(a-1)*one-a*x),(V,(a-1)*one-a*y),(mul(U,V),1-xx-a*det)],
          [(O,(-f)*one),(U,one),(V,one)]]
    # Sum of three omitted weights belongs to [3p,3h].
    for t,sg in [(3-b-3*h,-1),(3-a-3*p,1)]:
        base.append([(O,(sg*t)*one),(U,(-sg)*one),(V,(-sg)*one)])
    yield from geom(int(env('LOC','4')),al,env('LOCAL','SBTR'),base)
def aux(al):
    yield from free()
    yield from capmark(al)
    yield from extra()
def run(d):
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=aux
    info=setup(d,(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
if __name__=="__main__":run(int(sys.argv[1]))
