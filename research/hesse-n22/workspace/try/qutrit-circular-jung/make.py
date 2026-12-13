from field import optimize
from proof import cell
import time,functools,json,gzip,sys
def create(tilt,factor):
    unit=10**10
    params=[unit,10000,tilt,factor]
    t0=time.perf_counter()
    @functools.lru_cache(None)
    def node(s,t):
        val,x=optimize(s,t,tilt/10000,factor/10000)
        if val>=.9999999:raise ValueError((s,t,val,params))
        return [round(unit*z) for z in x]
    n=0
    def visit(i,j,m):
        nonlocal n
        data=[node((i+k%2)/m,(j+k//2)/m)for k in range(4)]
        if cell(i,j,m,data,params):
            n+=1
            return [1,data]
        if m>1024:raise ValueError((i,j,m,data,params))
        return [0]+[visit(2*i+k%2,2*j+k//2,m*2)for k in range(4)]
    tree=visit(0,0,1)
    print(params,"leaves",n,node.cache_info(),"seconds",time.perf_counter()-t0,flush=True)
    return params,tree
if __name__=="__main__":
    p=[int(s)for s in sys.argv[1:]]
    if not p:p=[625,8920]
    assert len(p)%2==0
    data=[create(*z)for z in zip(p[::2],p[1::2])]
    with gzip.GzipFile("coupling.json.gz","wb",mtime=0)as f:
        f.write(json.dumps(data,separators=(',',':')).encode("ascii"))
