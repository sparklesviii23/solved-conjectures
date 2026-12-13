from edges import *
import pickle
def omit(box):
    return box[0]>=box[5]
def children(box,k):
    lo=list(box);hi=list(box)
    lo[k+4]=hi[k]=(box[k]+box[k+4])//2
    assert box[k]<hi[k]<box[k+4]
    return [tuple(t)for t in (lo,hi)if not omit(t)]
def boxkeys(s,box):return [((s+1)//2,)+x for x in corner(box)]
@lru_cache(None)
def reader():return connect()
def choose(task):
    s,box=task
    Z=encode(reader(),s,box)
    if Z is None:return s,box,-2,-1
    A=evaluate(s,box,Z)
    low=A.min()
    if low>2.e-6:return s,box,-1,low
    axis=int(predict(A-2.e-6))
    width=[box[k+4]-box[k]for k in range(4)]
    if width[axis]<2 or min(width)*256<max(width)and width[axis]==min(width):
        axis=int(np.argmax(width))
    return s,box,axis,low
def passlevel(ex,db,tasks):
    t0=time.perf_counter()
    passed=[];bad=[];more=[];splits=[];news=set()
    edges=Counter();low=np.inf
    for s,box,k,d in ex.map(choose,tasks,chunksize=12):
        if k<0:
            (passed if k==-1 else bad).append((s,box))
            if k==-1:low=min(low,d)
            continue
        edges[k]+=1
        splits.append((s,box,k))
        for b in children(box,k):
            more.append((s,b))
            news.update(boxkeys(s,b))
    ix=sorted(news-keys(db))
    print("cells",len(tasks),"pass",len(passed),"low",low,"missing",len(bad),"splits",dict(edges),"next",len(more),"new",len(ix),"seconds",time.perf_counter()-t0,flush=True)
    return passed,splits,more,bad,ix
def start(n,seed=0,count=0):
    tasks=list(boxes(n,1))+list(boxes(n,-1))
    if seed:
        np.random.default_rng(seed).shuffle(tasks)
    if count:tasks=tasks[:count]
    return tasks
def run(name,n,steps,seed=0,count=0,limit=120000):
    db=connect()
    dest=where/(name+".pkl")
    if dest.exists():
        with dest.open("rb")as f:hist,tasks,news=pickle.load(f)
    else:
        hist=[];tasks=start(n,seed,count)
        news=set(k for s,b in tasks for k in boxkeys(s,b))-keys(db)
    with ProcessPoolExecutor(max_workers=int(os.environ.get("N22WORKERS","7")))as ex:
        for i in range(steps):
            if not tasks:break
            todo=sorted(set(news)-keys(db))
            print(name,"level",len(hist),"cells",len(tasks),"nodes",len(todo),"db",len(keys(db)),flush=True)
            if len(todo)>limit:break
            if todo:add(db,ex,todo)
            p,s,tasks,b,news=passlevel(ex,db,tasks)
            hist.append((p,s,b))
            tmp=dest.with_suffix(".tmp")
            with tmp.open("wb")as f:pickle.dump((hist,tasks,news),f)
            tmp.replace(dest)
if __name__=="__main__":
    run(sys.argv[1],*(int(t)for t in sys.argv[2:]))
