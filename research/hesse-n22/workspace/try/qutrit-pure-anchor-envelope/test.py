from pair import *
from scipy.optimize import linprog
def fit(G,free):
    p=G.shape[1]
    result=linprog(np.r_[np.zeros(p),-1.],A_ub=np.c_[-G,np.ones(len(G))],b_ub=np.zeros(len(G)),bounds=[(-1.,1.)]*free+[(0.,1.)]*(p-free)+[(None,None)],method='highs-ipm',options={'primal_feasibility_tolerance':1.e-9,'dual_feasibility_tolerance':1.e-9})
    if not result.success:raise ArithmeticError(result.message)
    return result.x[:-1],-result.fun,-result.ineqlin.marginals
def data(row,n,N,q):
    f=feats(row,n)
    g=harmonics(row,N,q)
    return np.vstack([f,np.outer(g,D[0,:9])])
def test(rows,n,N,q,tag,v=.79313,loops=30):
    start=time.perf_counter()
    cache=[]
    cuts=[];ix=[];xs=[]
    dim=len(feats(rows[0],n))
    for j,row in enumerate(rows):
        O=Oracle(row,v)
        x=O.extreme(np.zeros(9))
        if x is None:continue
        L=data(row,n,N,q)
        ix.append(j);xs.append(x);cuts.append(L@x)
        cache.append((j,L,O))
    print("ready",len(cache),dim,len(cuts[0]),time.perf_counter()-start,flush=True)
    for it in range(loops):
        z,gap,weights=fit(np.array(cuts),dim)
        np.savez(tag+".npz",z=z,gap=gap,weights=weights,idx=ix,X=xs,G=rows)
        if gap<1.e-7:
            print("miss",it,gap,flush=True);return
        vals=[]
        for j,L,O in cache:
            obj=z@L
            x=O.extreme(obj)
            if x is None:continue
            val=obj@x
            vals.append(val)
            if val<gap-1.e-7:
                ix.append(j);xs.append(x);cuts.append(L@x)
        print(it,'margin',round(gap,9),'observed min',round(min(vals),9),'cuts',len(cuts),'time',time.perf_counter()-start,flush=True)
        if min(vals)>max(1.e-7,gap*.25):break
if __name__=="__main__":
    n,N,q,mesh,count,loops=map(int,sys.argv[1:7])
    rows=np.array(list(lattice(mesh,6)))
    if count:rows=np.vstack([rows,geometry(count)])
    test(rows,n,N,q,sys.argv[7],float(os.getenv('VIS','.79313')),loops)
