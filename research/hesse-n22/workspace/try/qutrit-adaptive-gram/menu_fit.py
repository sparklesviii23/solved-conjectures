import split
import fit as engine
from fit import *
from menu import specs,select
import sdp
def emit(name,op,i,j,co,poly,d,alpha,m,lean):
    for bi,(n,ops) in enumerate(atable(d,op=='R')):
        if not select(name,op,i,j,d,*blocks(d,op=='R')[bi],lean):continue
        norms={}
        def groupmat(x,y):
            out=[]
            for b,g in co:
                e=add(add(x,y),g)
                if e not in norms:norms[e]=[sdp.scatter(H,e,op,i,j,alpha,m,0) for H in ops]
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
                for c,G in lookup[i1,i2]:
                    for key,w in G[k].items():col[key]=col.get(key,0)+w*(mul*c)
                cols.append(col)
        yield (name,op,i,j,bi),N,cols
def three(D,inc,alpha,m,a,b,c,k=2):
    assert not inc
    D=int(os.getenv("MOM",2));plus=int(os.getenv("PLUS",0));lean=int(os.getenv("LEAN",1))
    yield from quartic.morecols(D,inc,2)
    yield from columns(D,inc)
    for name,md,i,j,co,poly,h in specs(a,b,c,plus):
        if md=='P':
            yield from capacity(name,co[0][1],i,h,inc)
            continue
        yield from emit(name,md,i,j,co,poly,h,alpha,m,lean)
class Proxy:
    gram=staticmethod(three)
engine.quartic=Proxy()
if __name__=='__main__':engine.fit(*map(int,sys.argv[1:3]),*map(float,sys.argv[3:5]),*map(int,sys.argv[5:]))
