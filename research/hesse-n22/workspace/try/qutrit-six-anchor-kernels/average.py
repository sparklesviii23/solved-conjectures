"""Condition at a uniform anchor and exchange it with the first free vertex."""
from marked import *
import marked
def transfers():
    # A=3-u-4v represents the omitted resolving weight in a conditional expectation.
    mark={(0,0):Q(3),(1,0):Q(-1),(0,1):Q(-4)}
    p=one
    for k in range(RNG+1):
        for N,L in [(I,I),(Z,X)]:
            for a,b in [(O,O),(U,mark),(mark,U),(mul(U,mark),mul(U,mark))]:
                R=orient(0,[(a,N*p)])
                push(R,orient(2,[(b,L*p)]),-1)
                yield ('trade',),0,[R]
        p=p*(2*x-1)
    if not int(env("ALL",0)):return
    rev=(2,1,0)
    # When neither of the swapped weights occurs the third vertex need not be contracted.
    import scipy.linalg as la
    for w0 in [O,V,mul(V,V)]:
        cols=[]
        for i in (0,1):
            for sz,ms in atable(int(env("CROSS",6)),False):
                for M0 in ms:
                    r=orient(i,[(w0,M0)])
                    push(r,orient(rev[i],[(w0,M0.perm(rev))]),-1)
                    if r:cols.append(r)
        keys={}
        for d in cols:
            for k in d:keys.setdefault(k,len(keys))
        Y=np.zeros((len(keys),len(cols)))
        for j,r in enumerate(cols):
            for k,z in r.items():Y[keys[k],j]=z
        _,R,piv=la.qr(Y,mode='economic',pivoting=True)
        take=sum(abs(R.diagonal())>1e-8)
        for t in piv[:take]:
            yield ('swap',),0,[cols[t]]
def mixed(a):
    yield from transfers()
    yield from marked.aux(a)
if __name__=="__main__":
    vis=Q(env("VIS",".79313"))
    tensor.auxiliary=mixed
    info=setup(int(sys.argv[1]),(1-vis)/3)
    solver.solve([info],int(env("IT",65)),float(env('TOL',2.e-8)))
