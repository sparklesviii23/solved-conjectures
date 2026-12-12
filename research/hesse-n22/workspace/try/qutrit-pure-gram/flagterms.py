from pg import *
import pg
@memo(None)
def chains(n,d,fmax):
    edges=[(i,j) for i in [*range(n),F] for j in [*range(n),F] if (i,j)!=(F,F)]
    result=[]
    def extend(x,left,c,uf,first):
        result.append((x,tuple(c),uf))
        for h in range(first,len(edges)):
            i,j=edges[h]
            z=int(i!=F)+int(j!=F)
            if z>left or uf+2-z>fmax:continue
            u=c.copy()
            if i!=F:u[i]-=1
            if j!=F:u[j]+=1
            extend(x+((i,j),),left-z,u,uf+2-z,h)
    extend((),d,[0]*n,0,0)
    return result
@memo(None)
def termsF(n,d,charge):
    p=[*range(n),F]
    fmax=int(os.getenv("FMAX",d+1))
    out=defaultdict(list)
    for k in os.getenv("KINDS","svn"):
        targets=[None] if k=='s' else p if k=='v' else itertools.combinations(p,2)
        for t in targets:
            c0=[0]*n
            if k=='v' and t!=F:c0[t]+=1
            if k=='n':
                for i in t:
                    if i!=F:c0[i]-=1
            used=sum(abs(z) for z in c0)
            nf={'s':0,'v':1,'n':2}[k]-used
            if nf>fmax or used>d:continue
            for x,c,_ in chains(n,d-used,fmax-nf):
                z=tuple(a+b for a,b in zip(c,c0))
                if sum(abs(t) for t in z)>charge:continue
                out[k,z].append((t,x))
    return dict(out)
pg.terms=termsF
def count(n,d):
    for mode in 'SVUT':
        sizes=[len(rows) for k,c,rows in reps(n,d,mode,int(os.getenv("CHARGE",2)),1)]
        print(n,d,mode,len(sizes),max(sizes),sum(s*(s+1)//2 for s in sizes),sorted(sizes,reverse=True)[:6])
if __name__=="__main__":
    {'count':count,'run':run}[sys.argv[1]](*map(int,sys.argv[2:4]))
