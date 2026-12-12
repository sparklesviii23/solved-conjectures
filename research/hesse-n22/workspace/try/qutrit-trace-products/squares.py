"""Products between a trace factor and a loss operator."""
from quartic import *
from verify3 import schemes
import sdp,quartic,solver
import inspect
os.environ['Q']='2'
def delta(C,key,b):
    if b:C[key]=C.get(key,0)+b
def transfer(C,e,t,pair,x=1):
    for (m,j,k),z in expand(pair):
        if m>=2 and j==0 and t!=3:
            a,b=sorted((m-2,t));key=(e,0,6+3*a+b,0,k)
        else:key=(e,0 if t==3 else 1+t,m,j,k)
        delta(C,key,z*x)
def linear(terms):
    C={}
    for e,i,H,t in terms:
        for ep,r in mapto(e):
            tag=3 if t==3 else r[t]
            j=3 if i==3 else r[i]
            M=H.perm(r)
            if j==3:
                assert not M.B and tag!=3
                j,tag=tag,3
            out=blank();out[1][j]=M
            transfer(C,ep,tag,out)
    return C
def tagged(e,t,mode,i,j,H,alpha,m,top,which):
    # tag t (slot 0) multiplies the given loss by t-mM or top M-t
    C={}
    for ep,r in mapto(e):
        ii,jj=r[i],r[j]
        W=H.perm(r);tag=r[t]
        if mode in 'TBSR':
            out=blank()
            apply(out,(0,1,2),mode,ii,jj,W,{(ii,jj):alpha/(1-2*alpha)},alpha)
            transfer(C,ep,tag,out,which)
            transfer(C,ep,3,out,-m if which==1 else top)
        else:
            assert mode in 'LH' and not W.B
            q=m if mode=='L' else top
            a,b=sorted([tag,ii])
            for k,z in W.c.items():
                sg=1 if mode=='L' else -1
                delta(C,(ep,0,6+3*a+b,0,k),sg*which*z)
                delta(C,(ep,0,2+tag,0,k),-sg*q*which*z)
                delta(C,(ep,0,2+ii,0,k),-sg*(m if which==1 else -top)*z)
                delta(C,(ep,0,5,0,k),sg*q*(m if which==1 else -top)*z)
    return C
def tagblocks(name,part,co,poly,D,alpha,m,top,types='TBSRLH'):
    t=0
    axes_=tuple(zip(part,[1,0,0]))
    for mode,i,j in list(orbits(axes_))+[(md,i,j) for md in 'LH' for kind,i,j in orbits(axes_) if kind=='S']:
        if mode not in types:continue
        for bi,n,ops in wt.raw(D,mode in 'RLH'):
            for sg in (1,-1):
                norms={}
                def groupmat(x,y):
                    out=[]
                    for b,g in co:
                        e=add(add(x,y),g)
                        if e not in norms:norms[e]=[tagged(e,t,mode,i,j,H,alpha,m,top,sg) for H in ops]
                        out.append((b,norms[e]))
                    return out
                lookup={(a,b):groupmat(x,y) for a,x in enumerate(poly) for b,y in enumerate(poly[:a+1])}
                N=n*len(poly);cols=[]
                for a in range(N):
                    i1,h=divmod(a,n)
                    for b in range(a+1):
                        i2,q=divmod(b,n)
                        u,v=max(h,q),min(h,q)
                        k=u*(u+1)//2+v
                        mul=2 if h==q and a!=b else 1
                        col={}
                        for g,G in lookup[i1,i2]:
                            for key,w in G[k].items():delta(col,key,w*(mul*g))
                        cols.append(col)
                yield (name,mode,i,j,bi,sg),N,cols
def moments(D,level):
    g=list(generate(D,1));n=9*(D+1)+3*(D+2)
    for t in (0,1):
        for i in ([1,2,3] if level==0 else [0,1,2,3]):
            if level==0 and i!=3 and i!=1+t:continue
            for y in g[i*n:(i+1)*n]:
                yield [(e,j,H,t) for e,j,H in y]
    for y in g[4*n:4*n+(12 if level else 6)]:
        yield [(e,j,H,0) for e,j,H in y]
    # tr(A_i Y) times the centered k-th cost trace
    for e in ([UV] if level==0 else [ZERO,U,V,UV]):
        r=one
        for _ in range(D+2):
            yield [(add(e,W),0,Y*r,2),(e,0,Y*(r*F(-9,7)),3),(add(e,U),0,Y*(r*F(1,7)),0),(add(e,V),0,Y*(r*F(1,7)),1)]
            r=r*(2*xx-1)
def extras(a,b,c,level):
    full=(0,0,0);ab=(0,0,1);bc=(0,1,1);asym=(0,1,2)
    h=[ZERO]
    yield full,[(1,UVW)],h,a
    yield ab,[(1,UV)],h,b
    yield bc,[(1,U)],[ZERO,V,W],c
    yield asym,[(3,UV),(-1,UUV)],h,c
    yield bc,[(3,U),(-1,UU)],h,c
    yield bc,[(1,UU)],h,c
    if level>=1:
        yield full,[(1,ZERO)],[ZERO,U,V,W],c
        yield ab,[(3,UV),(-1,UVW)],h,c
        yield bc,[(3,ZERO),(-1,U)],[ZERO,V,W],c
    if level>=2:
        yield bc,[(1,V)],[ZERO,U,W],c
        yield bc,[(1,add(V,W))],h,b
def search(D,inc,alpha,m,a,b,c,k=2):
    level=int(os.getenv("LEVEL",0))
    aa=int(os.getenv("A",8));bb=int(os.getenv("B",6));cc=int(os.getenv("C",6))
    top=(1/alpha-2)*float(os.getenv('TOP',1))
    for j,f in enumerate(moments(int(os.getenv('D',1)),level)):yield ('t',j),0,[linear(f)]
    if os.getenv('CUBE'):yield from quartic.original(D,inc,alpha,m,a,b,c,k)
    else:yield from quartic.gram(D,inc,alpha,m,a,b,c,k)
    for j,(part,co,poly,d) in enumerate(extras(aa,bb,cc,level)):
        yield from tagblocks(j,part,co,poly,d,alpha,m,top)
def main(v,m,a,b,c):
    P=wt.info(search(2,1,(1-v)/3,m,a,b,c))
    solver.solve([P],int(os.getenv("IT",65)))
if __name__=='__main__':main(*map(float,sys.argv[1:3]),*map(int,sys.argv[3:]))
