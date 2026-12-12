"""One marked weight. Scale all other weights to exploit an upper bound."""
from mark4 import *
import mark4
def markfree(terms,pos,scale,A0,t):
    b={}
    for r in perms:
        if pos<3 and r[pos]!=2:continue
        if pos==3 and r[0]==2:continue
        for e,i,H in terms:
            p,q,z=[e[r.index(j)] for j in base]
            if p<q:continue
            if (p,q) not in b:b[p,q]=box()
            V=H.perm(r)*(scale*(A0**z))
            if i==3 and t is None:b[p,q][1]=b[p,q][1]+V.c
            else:
                h=b[p,q][0][1];j=2 if i==3 else r[i]
                h[j]=h[j]+V*(1/t if i==3 else 1)
    return {(p,q,*key):v for (p,q),y in b.items() for key,v in parts(y) if v}
def putfree(H,e,mode,i,j,alpha,m,inc):
    p,q,z=e;assert z==0
    pair=box()
    for r in [(0,1,2),(1,0,2)]:
        if e[r[0]]<e[r[1]]:continue
        h,k=r[i],r[j]
        W=H.perm(r)
        if mode in 'TBSR':
            apply(pair[0],(0,1,2),mode,h,k,W,{(h,k):max(1/(1/alpha-2),bounds[h][0]/bounds[k][1])},alpha)
        elif mode in 'LH':
            sg=1 if mode=='L' else -1
            g=bounds[h][0 if mode=='L' else 1]
            Y=pair[0][1];Y[h]=Y[h]+W*sg
            pair[1]=pair[1]+W.c*(-sg*g)
    return {(max(p,q),min(p,q),*key):v for key,v in parts(pair) if v}
def cap2(e,i,A0,d,t):
    for bi,n,ops in wt.raw(d,False):
        vals=[]
        for H in ops:
            z=[(e,i,I*(H.tr()*3))]
            for k,t1 in enumerate([U,V,W]):
                v=H.c+sum((m*G[j,k]*G[k,l] for (l,j),m in H.B.items()),P())
                z.append((add(e,t1),i,I*(v*(-1))))
            vals.append(markfree(z,2,1,A0,t))
        yield ('cap',e,i,bi),n,vals
def scalev(cols,y,mark,reverse=False):
    for col in cols:
        for key in col:
            deg=key[0]+key[1] if mark else sum(key[0])
            col[key]*=y**(-deg if reverse else deg)
    return cols
def columns2(mark,D,level,A0,t,u):
    for j,(name,y,q,pos,scale) in enumerate(centered(D,level)):
        yield (name,j),0,scalev([markfree(q,pos,scale,A0,t) if mark else writefields(fields(y))],u,mark)
def gramcone(mark,D,level,alpha,A0,t,m,top,a,b,c,k=2):
    global bounds
    u=float(os.getenv('CAP',A0))/3
    bounds=[(m,(1/alpha-2)*top)]*2+[(float(os.getenv('TMIN',m)),float(os.getenv('TMAX',(1/alpha-2)*top))) if t is None else (t,t)]
    if level>=2:
        for e in (U4,U3,U3V,U2V2):
            if e not in E:E.append(e)
    yield from columns2(mark,D,level,A0,t,u)
    if not mark:
        fun=quartic.gram if level>=2 else quartic.original
        for key,n,cols in fun(D,1,alpha,m,a,b,c,k):
            if n>0:
                if key[0]=='cap':
                    e=U if key[1]=='x' else UV if key[1]=='xy' else None
                    if e is None:
                        # cap3 lacks the exponent in its key. Infer the minimum weight degree.
                        degrees=[sum(z[0]) for col in cols for z in col]
                        h=min(degrees) if degrees else 0
                    else:h=sum(e)
                    for col in cols:
                        for z in col:
                            if sum(z[0])>h:col[z]*=u
                yield key,n,cols
    else:
        f=sdp.scatter;sdp.scatter=putfree
        for j,(axes_,co,poly,d) in enumerate(specs(int(os.getenv('MA',a)),int(os.getenv('MB',b)),c,level)):
            yield from blocks1(j,axes_,co,poly,d,alpha,m,int(t is None))
        sdp.scatter=f
        for e in [ZERO,U,UV]+([UU,UUV] if level>=2 else []):
            for i in ([0,1,2] if e[0]!=e[1] else [0,2])+([3] if t is None else []):
                for key,n,cols in cap2(e,i,A0,c,t):
                    for col in cols:
                        for z in col:
                            if z[0]+z[1]>sum(e):col[z]*=u
                    yield key,n,cols
def solveone(v,A0,m,a,b,c):
    t=float(os.getenv('TFIX')) if os.getenv('TFIX') else None
    top=float(os.getenv('TOP',m))
    level=int(os.getenv("LEVEL",2))
    os.environ['TOP']=str(top)
    P=[]
    for h in (False,True):
        print('mark',h,'params',A0,t,m,top,level,flush=True)
        P.append(wt.info(gramcone(h,2,level,(1-v)/3,A0,t,m,top,a,b,c)))
    solver.solve(P,int(os.getenv('IT',75)))
if __name__=='__main__':solveone(*map(float,sys.argv[1:4]),*map(int,sys.argv[4:]))
