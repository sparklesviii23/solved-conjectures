from features import *
def initial(rows,seeds):
    rng=np.random.default_rng(4332)
    for j,row in enumerate(rows):
        O=Oracle(row)
        s=O.extreme(np.zeros(9))
        if s is None:continue
        X=[s]
        for t in range(seeds):
            c=rng.normal(size=9)
            x=O.extreme(c)
            if x is not None:X.append(x)
        yield j,O,np.vstack(X)
def cloud(rows,name,seeds):
    start=time.perf_counter()
    idx=[];values=[]
    for j,O,X in initial(rows,seeds):
        idx.extend([j]*len(X));values.extend(X)
    np.savez(name+'.npz',idx=idx,X=values,rows=rows)
    print("cloud",name,len(idx),"positions",len(set(idx)),"t",time.perf_counter()-start,flush=True)
def optimize(src,tag,n=3,hn=4,degree=1,mixed=0,steps=12,filtering=0):
    d=np.load(src+'.npz')
    rows=d['rows']
    t=time.perf_counter()
    cache=[];ix=[];xs=[];cuts=[]
    for j in np.unique(d['idx']):
        X=d['X'][d['idx']==j]
        G=profile(rows[j],n,hn,degree,mixed)
        O=Oracle(rows[j])
        cache.append([j,O,X,G])
        ix.extend([j]*len(X));xs.extend(X);cuts.extend(data(G,X))
    free=27*n
    print("ready",len(cache),free,len(cuts[0]),len(cuts),time.perf_counter()-t,flush=True)
    for it in range(steps):
        z,gap,weights=fit(np.array(cuts),free)
        np.savez(tag+".npz",z=z,gap=gap,weights=weights,idx=ix,X=xs,rows=rows)
        if gap<1.e-7:
            print("miss",it,gap,flush=True);return
        vals=[]
        for rec in cache:
            j,O,X,G=rec
            M=np.einsum('t,tij->ij',z,G)
            x,b=oracle(O,X,M,-gap/4,steps=3+it//4)
            vals.append(b)
            if b<gap-2.e-7:
                ix.append(j);xs.append(x);cuts.append(np.einsum('iab,a,b->i',G,x,x))
                rec[2]=np.vstack([X,x])
        print(it,'margin',round(gap,9),'observed min',round(min(vals),9),'cuts',len(cuts),'time',time.perf_counter()-t,flush=True)
        if min(vals)>max(1.e-7,gap*.25):break
if __name__=="__main__":
    if sys.argv[1]=='cloud':
        mesh,num,seed=map(int,sys.argv[3:6])
        rows=np.vstack([list(lattice(mesh,6)),geometry(num)])
        cloud(rows,sys.argv[2],seed)
    else:optimize(sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
