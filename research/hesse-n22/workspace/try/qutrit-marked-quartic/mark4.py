from quartic import *
from center import *
import sdp,quartic,solver
os.environ['Q']='2'
def specs(a,b,c,level):
    sym=(0,0,1);asym=(0,1,2);one=[ZERO]
    yield sym,[(1,UV)],one,a
    yield asym,[(1,U)],[ZERO,V],b
    yield asym,[(3,UV),(-1,UUV)],one,c
    yield asym,[(3,U),(-1,UU)],one,c
    yield asym,[(1,UU)],one,c
    yield sym,[(1,ZERO)],[ZERO,U,V],c
    yield asym,[(3,ZERO),(-1,U)],[ZERO,V],c
    if level>=2:
        yield sym,[(1,UV)],[ZERO,U,V],c
        yield asym,[(1,U)],[ZERO,U,V],c
        yield asym,[(3,U),(-1,UU)],[ZERO,V],c
        yield asym,[(1,UU)],[ZERO,V],c
        yield asym,[(3,UUV),(-1,(3,1,0))],one,c
        yield asym,[(3,UU),(-1,(3,0,0))],one,c
        yield sym,[(9,UV),(-3,UUV),(-3,(1,2,0)),(1,(2,2,0))],one,c
def put2(H,e,mode,i,j,alpha,m,inc):
    p,q,z=e;assert z==0
    pair=blank()
    for r in [(0,1,2),(1,0,2)]:
        if e[r[0]]<e[r[1]]:continue
        h,k=r[i],r[j]
        apply(pair,(0,1,2),mode,h,k,H.perm(r),{(h,k):max(1/(1/alpha-2),bounds[h][0]/bounds[k][1])},alpha)
    return {(max(p,q),min(p,q),*key):v for key,v in expand(pair) if v}
def capacity2(e,i,A0,d):
    for bi,n,ops in wt.raw(d,False):
        vals=[]
        for H in ops:
            z=[(e,i,I*(H.tr()*3))]
            for k,t in enumerate([U,V,W]):
                v=H.c+sum((m*G[j,k]*G[k,l] for (l,j),m in H.B.items()),P())
                z.append((add(e,t),i,I*(v*(-1))))
            vals.append(marked(z,2,1,A0,1))
        yield ('cap',e,i,bi),n,vals
def gram(mark,D,alpha,A0,t,m,top,a,b,c,k=2):
    global bounds
    level=int(os.getenv("LEVEL",2))
    bounds=[(m,(1/alpha-2)*top)]*2+[(t,t)]
    if level>=2:
        for e in (U4,U3,U3V,U2V2):
            if e not in E:E.append(e)
    for j,(name,y,q,pos,scale) in enumerate(centered(D,level)):
        yield (name,j),0,[marked(q,pos,scale,A0,t) if mark else writefields(fields(y))]
    if not mark:
        fun=quartic.gram if level>=2 else quartic.original
        for key,n,cols in fun(D,1,alpha,m,a,b,c,k):
            if n>0:yield key,n,cols
    else:
        f=sdp.scatter;sdp.scatter=put2
        for j,(axes_,co,poly,d) in enumerate(specs(int(os.getenv('MA',a)),int(os.getenv('MB',b)),c,level)):
            yield from blocks1(j,axes_,co,poly,d,alpha,m,0)
        sdp.scatter=f
        for e in [ZERO,U,UV]+([UU,UUV] if level>=2 else []):
            for i in ([0,1,2] if e[0]!=e[1] else [0,2]):yield from capacity2(e,i,A0,c)
def runmark(v,A0,t,a,b,c):
    m=float(os.getenv('LO',t))
    top=float(os.getenv('TOP',m))
    os.environ['TOP']=str(top)
    P=[]
    for h in (False,True):
        print('mark',h,flush=True)
        P.append(wt.info(gram(h,2,(1-v)/3,A0,t,m,top,a,b,c)))
    solver.solve(P,int(os.getenv('IT',75)))
if __name__=='__main__':runmark(*map(float,sys.argv[1:4]),*map(int,sys.argv[4:]))
