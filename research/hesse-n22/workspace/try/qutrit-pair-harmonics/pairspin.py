"""Additional positive and complementary tensor kernels for two free labels."""
import spherical,os,sys
import kernels,four
from fractions import Fraction as F
def tables():
    for m in range(1,4):
        for n in range(0,m+1):
            if m+n>4:continue
            for r in ([1,-1] if m!=n else [1]):
                # sign indicates which slot sends the extra copies
                for flag in (0,1):
                    if flag and (m,n,r)==(1,0,1):continue
                    yield (m,n,r,flag)
def coeffs(m,n,r,flag):
    u,v=((2,3) if r==1 else (3,2))
    t=four.eg(u,v);s=four.eg(v,u);z=t*(m-n)
    if flag:yield -F(1,3),t*m+s*n
    elif n==0:yield 1,z
    elif n==1:
        yield F(m+2,2),z+t+s
        yield -F(m,2),z
    elif n==2 and m==2:
        for i,k in enumerate([1,-8,10]):yield F(k,3),(t+s)*i
    else:raise ValueError((m,n))
def lists(d):
    level=int(os.getenv("UNIT",2))
    for mode in os.getenv("EXT","SB"):
        for k in (['sca'] if mode=='R' else ['col','nor','sca']):
            for m,n,r,flag in tables():
                limit=d-(m+n+1)//2
                for e,gen in kernels.sample_groups(k,limit,level,[r*(m-n)]):
                    def deg(g):
                        a,x=g
                        return sum(i//4==2 for i in x)+(k=='nor' and 2 in a)+sum(i%4==2 for i in x)+(k=='col' and 2 in a)
                    # Reject groups supported on already-contracted terms, but keep the mixed terms.
                    if max((deg(g)+m+n for g in gen),default=0)<4:continue
                    yield (mode,k,m,n,r,flag),gen
def make(d,al,low,hi):
    for (mode,k,m,n,r,flag),gen in lists(d):
        cols=[]
        terms=[(float(c),t) for c,t in coeffs(m,n,r,flag)]
        for j,b in enumerate(gen):
            for i,c in enumerate(gen[:j+1]):
                C={}
                f=1+(i!=j)
                for s,g in four.pair(k,b,c):
                    if flag:kernels.diagonal(C,5,mode,g,s*f,al)
                    kernels.diagonal(C,4,mode,g,s*f*(-1/3 if flag else 1),al)
                for s,(a0,a1,x) in four.pair(k,b,kernels.other(c)):
                    for h,t in terms:
                        g=four.mon(a0,a1,x+t)
                        four.occurs(g)
                        four.emit(C,mode,g,s*f*h,al,low,hi)
                cols.append(C)
        yield ('aug',mode,k,m,n,r,flag),len(gen),cols
def setup():
    old=kernels.generators
    def new(d,al,low,hi):
        yield from old(d,al,low,hi)
        yield from make(d,al,low,hi)
    kernels.generators=new
    return spherical.setup()
if __name__=="__main__":
    eng=setup()
    if len(sys.argv)>1:
        eng.fit(4,0,float(sys.argv[1]),.4,12,10,6)
    else:
        from collections import Counter
        G=list(make(4,1/12,.4,4))
        print(len(G),sum(len(h) for _,n,h in G),max(n for _,n,h in G))
        print(Counter(q[0] for q in set(m for _,n,h in G for t in h for m in t)))
