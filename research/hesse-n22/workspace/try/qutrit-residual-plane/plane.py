"""Average binary tests on the planes orthogonal to the six omitted contacts."""
from wide import *
import wide,sdp
def comp(H,i):
    cols={}
    for (r,t),p in H.B.items():
        cols[r,i]=cols.get((r,i),P())+p*G[t,i]
        cols[i,t]=cols.get((i,t),P())+p*G[i,r]
    B=outer(i,i)
    return B*(H.c*2)+A(0,cols)
def ev(H,i):
    return H.c+sum((m*G[j,i]*G[i,k] for (k,j),m in H.B.items()),P())
def plant(H,alpha,e,i,j):
    # i gets R, j gets Q-R; an index equal to j gives a binary test
    b=H.tr();t=I*b
    r=(t-H)*3
    k=r-I*(r.tr()*alpha)
    yield e,i,k
    yield e,j,t*(6-12*alpha)-k
    yield e,3,t*(-9*alpha)
    for l,a in enumerate((U,V,W)):
        q=add(e,a)
        r=t-I*ev(H,l)-outer(l,l)*b-H+comp(H,l)
        k=r-I*(r.tr()*alpha)
        yield q,i,k*(-1)
        yield q,j,k-t*(1-2*alpha)+outer(l,l)*b
        yield q,l,t*alpha
def rest(H,e,lower,endpoint):
    sg=1 if lower else -1
    yield e,3,H*(9*sg*(1-endpoint))
    for l,a in enumerate((U,V,W)):
        q=add(e,a)
        yield q,3,H*(sg*endpoint)
        yield q,l,H*(-sg)
def spec(d,k=1):
    for e in [ZERO,U,UV]:
        c=e
        for mode,i,j in orbits(c):
            if mode=='B' and k>=1:yield 'pair',e,i,j,d
            if mode=='S':yield 'bin',e,i,i,d
        yield 'low',e,0,0,d
        yield 'high',e,0,0,d
def gram(D,inc,alpha,m,a,b,c,k=0):
    assert inc
    yield from original(D,inc,alpha,m,a,b,c,k)
    t=float(os.getenv('TOP',1))
    for mode,e,i,j,d in spec(c,int(os.getenv('PAIR',1))):
        for bi,n,ops in wt.raw(d,mode!='pair'):
            cols=[]
            for H in ops:
                if mode in ('pair','bin'):l=plant(H,alpha,e,i,j)
                else:l=rest(H,e,mode=='low',m if mode=='low' else t*(1/alpha-2))
                cols.append(writefields(fields(l)))
            yield (mode,e,i,j,bi),n,cols
original=sdp.gram
sdp.gram=gram
if __name__=='__main__':run(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
